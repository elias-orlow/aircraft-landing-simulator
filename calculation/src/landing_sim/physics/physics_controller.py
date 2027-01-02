# --- this module is the controller of the physics modules ---
import numpy as np

from landing_sim.numerics import euler, dgl
from landing_sim.physics import air, regulator, inertia_torque, forces, coefficients, offsets
from landing_sim.application.state import Phase
from landing_sim.util import offset_util

# key values not final - ai generated
def set_physical_constants(config_dict: dict):
    air.set_constants(
        user_y_max=config_dict["user_y_max"],
        user_y_min=config_dict["user_y_min"],
        user_t_max=config_dict["user_t_max"],
        user_t_min=config_dict["user_t_min"],
        user_varphi=config_dict["user_varphi"],
    )

    regulator.set_constants(
        y_alpha_mappings=config_dict["y_alpha_mappings"],
        y_thrust_mappings=config_dict["y_thrust_mappings"],
    )

    coefficients.set_constants(
        c_A_slope=config_dict["c_A_slope"],
        c_A_fall_slope=config_dict["c_A_fall_slope"],
        alpha_stall=config_dict["alpha_stall"],
        c_A_flat_drop=config_dict["c_A_flat_drop"],
        delta_c_W_parasitic_flaps=config_dict["delta_c_W_parasitic_flaps"],
        delta_c_W_parasitic_landing_gear=config_dict[
            "delta_c_W_parasitic_landing_gear"
        ],
        c_W_parasitic=config_dict["c_W_parasitic"],
    )

    forces.set_constants(
        max_thrust=config_dict["max_thrust"],
        epsilon_deg=config_dict["epsilon_deg"],
        wing_area=config_dict["wing_area"],
        gravitational_constant=config_dict["gravitational_constant"],
        roll_friction_coefficient=config_dict["roll_friction_coefficient"],
        braking_friction_coefficient=config_dict["braking_friction_coefficient"],
        wind_speed=config_dict["wind_speed"],
        mass=config_dict["mass"],
    )

    inertia_torque.set_constants(
        mass=config_dict["mass"],
        length=config_dict["length"],
    )
    
    offsets.set_constants(
        offset_vecs=config_dict["offset_vecs"]
    )

def run_physics_calculations(z, dt, phase, t):
    """
    Ein Schritt der Physik Berechnung (Offsets, Phasenwechsel, Physikmodule, Euler-Schritt).
    """
    
    z = z.copy()

    # falls die phase gewechselt werden muss stellt dieser loop sicher, dass der offset nach dem wechsel neu berechnet wird 
    while True:
        
        # state entpacken
        x, y, v_x, v_y, theta, omega = z

        ###########
        # Offsets #
        ###########
        offsets.update_continous_variables(phase, x, y, theta)
        
        # falls nicht in der luft, y position nachstellen
        if phase == Phase.CONTACT or phase == Phase.GROUND:
            z[1] += offsets.get_y_shift_difference()
        
        #################
        # Phasenwechsel #
        ################# 
        new_phase = check_for_phase_change(phase, offsets.get_rotated_offsets(), v_x, theta)
        if new_phase == phase:
            break
        elif new_phase == Phase.FINISHED:
            # wenn die simulation beendet wurde, muss vorzeitig beendet werden
            log_data = [t, x, y, v_x, v_y, theta, new_phase, offsets.get_rotated_offsets()]
            return z, new_phase, log_data
        else:
            # neue phase vorbereiten
            z = prepare_for_new_phase(z, phase, new_phase)
            phase = new_phase
    
    ###########################
    # Physikvariablen updaten #
    ###########################
    
    # luftdichte
    air.update_continuous_variables(float(z[1]))
    
    # regelung von schub und anstellwinkel
    gamma = np.rad2deg(np.atan2(v_y, v_x))
    match phase:
        case Phase.AIR:
            regulator.update_continous_variables(z[1])
            theta = gamma + regulator.get_alpha()
        case Phase.CONTACT | Phase.GROUND:
            # der regulator darf hier den anstellwinkel nicht vorgeben, da gamma und theta aus dem integrieren kommen
            alpha_from_state_pitch = theta - gamma
            regulator.update_continous_variables(z[1], alpha_from_state_pitch)
    
    # beiwerte fuer auftrieb und widerstand
    coefficients.update_continuous_variables()
    
    # kraftvektoren
    forces.update_continuous_variables(phase=phase, v=z[2:4])
    
    # drehmoment und traegheitsmoment falls kontaktphase 
    if phase == Phase.CONTACT:
        inertia_torque.update_continous_variables(
            s=np.array([z[0], z[1]]),
            s_force_point=offsets.get_rotated_offsets()[offsets.get_contact_index()],
            f_vec=forces.get_contact_f_vec()
        )
        
    ####################
    # DGLs vorbereiten #
    ####################
    match phase:
        case Phase.AIR:
            f = lambda z: dgl.f_air(z, forces.get_mass(), forces.get_f_x(), forces.get_f_y())
        case Phase.CONTACT:
            f = lambda z: dgl.f_contact(z, forces.get_mass(), forces.get_f_x(), forces.get_f_y(), inertia_torque.get_M(), inertia_torque.get_I())
        case Phase.GROUND:
            f = lambda z: dgl.f_ground(z, forces.get_mass(), forces.get_f_x())
    
    # werte loggen (TODO auslagern)
    log_data = [t, x, y, v_x, v_y, theta, phase, offsets.get_rotated_offsets()]
    
    #################
    # Euler Schritt #
    #################
    new_z = euler.step(f, z, dt)
    
    # theta in z ueberschreiben, damit es, obwohl es nicht numerisch berechnet wird, im z gespeichert wird
    if phase == Phase.AIR or phase == Phase.GROUND:
        new_z[4] = theta
    
    return new_z, phase, log_data


def check_for_phase_change(phase, rotated_offsets, v_x, theta) -> Phase: 
    """
    Prüft auf Wechselbedingungen und gibt die jeweils folgende Phase zurueck.
    """
    
    match phase:
        case Phase.AIR:
            if np.any(offset_util.check_for_level(rotated_offsets, 0.0)):
                return Phase.CONTACT
        case Phase.CONTACT:
            if np.abs(theta) < 0.1: # TODO PRÜFEN LÖST VIELLIECHT NICHT AUS
                return Phase.GROUND
        case Phase.GROUND:
            if v_x <= 0.0:
                return Phase.FINISHED
    return phase

def prepare_for_new_phase(z, phase, new_phase) -> np.ndarray:
    """
    Bereitet den Zustand auf die neue Phase vor und gibt den vorbereiteten Zustand zurueck
    """
    z = z.copy()
    
    match (phase, new_phase):
        case (Phase.AIR, Phase.CONTACT):
            z[3] = 0.0                 
            z[5] = 0.0                 
        case (Phase.CONTACT, Phase.GROUND):
            z[1] = 0.0
            z[3] = 0.0
            z[4] = 0.0
            z[5] = 0.0
        case _:
            raise ValueError(f"Übergang {phase} -> {new_phase} nicht vorgesehen")
    return z