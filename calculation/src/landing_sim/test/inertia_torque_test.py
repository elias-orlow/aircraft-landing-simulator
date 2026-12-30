import numpy as np

from landing_sim.physics import forces, coefficients, air, regulator, inertia_torque
from landing_sim.application.state import Phase
from landing_sim.numerics import dgl, euler
from landing_sim.util import plotter, offset_util

def test_contact():
    """
    Testet die Module 'forces', 'coefficients' und 'inertia_torque' in der Kontaktphase. Dazu wird ein Flugzeug mit einer Startgeschwindigkeit von 30 m/s und einer Anfangsneigung von 12 Grad simuliert. Das Flugzeug wird vereinfacht als Stab dargestellt. Es wird kein Schub verwendet; Rollreibung und Bremskraft wirken abhängig von der Normalkraft.
    
    1) Es werden keine konkreten Simulationsziele oder Sollwerte überprüft. Insbesondere werden Geschwindigkeit, Bremsweg und Endlage nicht mit erwarteten Werten verglichen.
    
    2) Der simulierte Verlauf wird lediglich grafisch dargestellt. Zusätzlich wird pro Simulationsschritt vorausgesetzt, dass mindestens ein Kontaktpunkt gefunden wird.
    """
    
    ###################
    # SETUP CONSTANTS #
    ###################
    
    wind_speed = 0                         # [m/s]
    rho = 1.225                            # [kg/m^3]
    g = 9.81                               # [m/s^2]
    s = 10                                 # [m^2]
    v_start = np.array([30, 0])            # [m/s]
    v_betrag = np.linalg.norm(v_start)     # [m/s]
    print("v_betrag ->", v_betrag)
    m = 1000                               # [kg]
    a_slope = 0.11                         # [1/deg]
    epsilon = 0.0                          # [deg]
    alpha_stall = 15                       # [deg]
    c_w_parasitic = 0.1                    # [-]
    f_s = 0.0                              # [N]
    roll_friction_coefficient = 0.02       # [-]
    braking_friction_coefficient = 0.25    # [-]

    # Kein Schub während des Kontakts.
    theta0 = -20.0                          # [deg]
    alpha = (
        theta0 - np.rad2deg(np.atan2(v_start[1], v_start[0]))
    )                                      # [deg]
    print(
        "alpha wird hier bestimmt durch alpha = theta - gamma. "
        "Da das Flugzeug sich hier nur in x-Richtung bewegt (v_y = 0), "
        "ist gamma ebenfalls = 0 deg."
    )
    print(f"alpha -> {alpha}")

    # Flugzeug als Stab zur Berechnung des Trägheitsmoments.
    plane_len = 14.0                       # [m]

    ##################################
    # SET CONSTANTS IN GLOBAL MODULE #
    ##################################

    air.override_luftdichte(rho)
    
    # not important here; the interpolated alpha function is not used here, as it is calculated from the theta (z). We just need it, so that the update function can interpolate the thrust (here always 0.0 during contact).
    regulator.set_constants(
        y_alpha_mappings=[(0.0, 0.0)],
        y_thrust_mappings=[(0.0, 0.0)]
    )
    
    coefficients.set_constants(
        c_A_slope=a_slope,
        c_A_fall_slope=-3,
        alpha_stall=alpha_stall,
        c_A_flat_drop=0.4,
        delta_c_W_parasitic_flaps=-1, # not used for this test
        delta_c_W_parasitic_landing_gear=-1, # not used for this test
        c_W_parasitic=c_w_parasitic,
    )
    
    forces.set_constants(
        max_thrust=f_s,
        epsilon_deg=epsilon,
        wing_area=s,
        gravitational_constant=g,
        roll_friction_coefficient=roll_friction_coefficient, 
        braking_friction_coefficient=braking_friction_coefficient,
        wind_speed=wind_speed,
        mass=m
    )
    
    inertia_torque.set_constants(
        mass=m,
        length=plane_len
    )
    
    #########################test_contact
    # CREATE CONTACT POINTS #
    #########################
    
    offset_vecs = np.array([
        [6.5,  0.9],    # vorne
        [4.8, -0.9],    # fahrwerk vorne
        [-2.0, -0.9],   # fahrwerk hinten
        [-7.5,  0.9],   # hinten
    ])
    
    #######################
    # CREATE STATE VECTOR #
    #######################
    
    x = 0.0
    y = 0.0
    v_x = v_start[0]
    v_y = v_start[1]
    theta = theta0
    omega = 0.0
    
    z = np.array([x, y, v_x, v_y, theta, omega])
    
    #########################
    # START LOOP WITH EULER #
    #########################
    
    sequence_offset_points = []
    variables_list = []
    steps = 200000
    dt = 0.0001
        
    for i in range(0, steps):
        x, y, v_x, v_y, theta, omega = z
        
        # the alpha gets calculated every step from the integrated values in state (theta, v)
        alpha = theta - np.rad2deg(np.atan2(v_y, v_x))
        
        ### update contact points with current orientation (theta) ###
        rotated_offsets = offset_util.rotate_offsets_at(
            vec_array=offset_vecs,
            deg=theta,
            origin_x=x,
            origin_y=y
        )
                
        ### shift for contact with y plane ###
        shift_difference = -np.min(rotated_offsets[:, 1])
        rotated_offsets = offset_util.shift_to_level(rotated_offsets, 0.0)
        z[1] += shift_difference
        
        ### determine contact point ###
        where_contact_vec = offset_util.check_for_level(rotated_offsets, 0.0)
        
        # one must touch ground, because it just got shifted to 0.0
        indices_contact = np.flatnonzero(where_contact_vec)
        assert(len(indices_contact) > 0)
        contact_index = indices_contact[0]
        
        ### update continuous variables ###
        regulator.update_continous_variables(y=y, alpha=alpha)
        coefficients.update_continuous_variables()
        forces.update_continuous_variables(phase=Phase.CONTACT,v=z[2:4])
        inertia_torque.update_continous_variables(
            s=np.array([x, y]),
            s_force_point=rotated_offsets[contact_index],
            f_vec=np.array([-np.sign(v_x) * (forces.state.f_RR + forces.state.f_B), forces.state.f_N]) # if it works, the force required here will be made into a getter method
        )
        
        ### update list of points in 2D space ###
        if i%100 == 0:
            # not every step for faster animation
            sequence_offset_points.append([o_point for o_point in rotated_offsets])
            
        # for creating different plots
        variables_list.append((dt*i, v_x, alpha, forces.state.f_A, forces.state.f_N, forces.state.f_B, x, theta))
        
        ### check for stop when plan is horizontal -> Phase.GROUND ###
        if np.abs(theta) < 0.1:
            print("FINISHED!!!")
            print(f"final theta {theta}")
            print(f"time: {dt*i}")
            print(f"step: {i}")
            break
        
        ### prepare f for correct phase (so the correct dgl is used) ###
        f = lambda z: dgl.f_contact(
            z=z,
            m=m,
            f_x=forces.get_f_x(),
            f_y=forces.get_f_y(),
            M=inertia_torque.get_M(),
            I=inertia_torque.get_I()
        )
        
        ### do an euler step ###
        z = euler.step(f, z, dt)
        
    plotter.plot_list_of_points(
        [(row[0], row[7]) for row in variables_list]
    )
    
    plotter.show_live_plot(
        sequence_of_point_lists=sequence_offset_points,
        xlim0=0,
        xlim1=50,
        ylim0=-10,
        ylim1=10,
        camera_follow_plane=True
    )
    
