# --- this module is the controller of the physics modules ---
from landing_sim.numerics import euler
from landing_sim.physics import air, regulator, inertia_torque, forces, coefficients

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
    return


def run_physics_calculations(z, dt, phase, t):
    
    # unzip state
    x, y, v_x, v_y, theta, omega = z

    # while True -> nur damit     
        # alpha handlen (abhängig von phase! -> 1. match)
        
        # offsets berechnen
        
        # falls contact: shiften
        
        ## CHECK FOR PHASE CHANGE
        
        # falls Phase.FINISHED -> return
        
        # falls change: prepare z, phase for new phase -> dont break so offsets and contact shifts are being calculated fresh
        # phase = ...
        
        # otherwise: break out of loop
    
    # end loop
    
    ## UPDATE STATE ON EVERY MODULE IN CORRECT ORDER
    # regulator 
        # TODO WIESO NICHT EINFACH DIE LOGIK AUSLAGERN UND IMMER ENTWEDER MIT Y UPDATEN ODER MIT GAMMA UND THETA
    # coeff
    # forces
    # inertia
    
    # match for phase and prepare f function with calculated forces
    f = ...
    
    # before euler step (calculates new state), log the previous state with util method
    # t mit loggen!
    log_data = ... # util.create_log(forces.get_f(), ...)
    
    ## CALL EULER STEP WITH PREPARED F
    new_z = euler.step(f, z, dt)
    
    return new_z, phase, log_data