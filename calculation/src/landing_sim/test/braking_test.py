import numpy as np

from landing_sim.util import plotter
from landing_sim.physics import air, coefficients, regulator, forces
from landing_sim.application.state import Phase
from landing_sim.numerics import dgl, euler

def test_braking():
    
    ###################
    # SETUP CONSTANTS #
    ###################
    
    # das wurde zum Teil (wie das meiste hier) aus dem horizontal flight test kopiert
        
    wind_speed = 0 # es wird nur x-richtung verwendet                   # [m/s]
    rho = 1.225 # hier als konstant angenommen                          # [kg/m^3]
    g = 9.81                                                            # [m/s^2]
    s = 10                                                              # [m^2]
    v_start = np.array([28, 0])                                         # [m/s]
    v_betrag = np.linalg.norm(v_start)                                  # [m/s]
    print("v_betrag ->", v_betrag)
    m = 1000                                                            # [kg]
    a_slope = 0.11                                                      # [1/deg]
    alpha = 3.0                                                         # [deg]
    epsilon = 0                                                         # [deg]
    alpha_stall = 15                                                    # [deg]
    c_w_parasitic = 0.1                                                 # [-]
    c_a = alpha * a_slope                                               # [-]
    print("c_a ->", c_a)
    f_s_max = 0.5 * rho * v_betrag**2 * s * (c_w_parasitic + (c_a**2)/10)   # [N]
    print("f_s ->", f_s_max)
    thrust_factor = 0.0
    
    # new and important: (keine exakten werte, nur schaetzung)
    roll_friction_coefficient = 0.02
    braking_friction_coefficient = 0.25
    
    
    
    ##################################
    # SET CONSTANTS IN GLOBAL MODULE #
    ##################################
    
    air.override_luftdichte(rho)
    
    regulator.override_alpha(alpha)
    
    regulator.override_thrust_factor(thrust_factor)
    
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
        max_thrust=f_s_max,
        epsilon_deg=epsilon,
        wing_area=s,
        gravitational_constant=g,
        roll_friction_coefficient=roll_friction_coefficient, 
        braking_friction_coefficient=braking_friction_coefficient, 
        wind_speed=wind_speed,
        mass=m
    )
    
    #######################
    # CREATE STATE VECTOR #
    ####################### 
    
    x = 0
    y = 0.0
    v_x = v_start[0]
    v_y = 0.0
    theta_contact = 0.0
    omega = 0.0
    
    z = np.array([x, y, v_x, v_y, theta_contact, omega])   
    
    #########################
    # START LOOP WITH EULER #
    #########################
    
    list_yx = []
    list_tx = []
    steps = 20000
    dt = 0.001
    
    for i in range(0, steps):
        x, y, v_x, v_y, theta_contact, omega = z
        
        ### update continuous variables ###
        coefficients.update_continuous_variables() 
        
        forces.update_continuous_variables(
            phase=Phase.GROUND,
            v=z[2:4],
        )
        
        ### update list of points in 2D space ###
        list_yx.append((x,y))
        list_tx.append((i*dt, x))
        
        ### prepare f for correct phase (so the correct dgl is used) ###
        f = lambda z: dgl.f_ground(
            z=z,
            m=m,
            f_x=forces.get_f_x()
        )

        # abbruchbedingung: wenn das flugzeug sich nicht mehr bewegt, ist die bremsphase beendet
        if v_x <= 0.0:
            print("PLANE STOPPED")
            print(f"x: {x}\t step: {i} \t time: {i*dt} \t v_x: {v_x}")
            break
        
        ### do an euler step ###
        z = euler.step(f, z, dt)
    
    # wenn die geschwindigkeit groesser als 0.1 m/s ist, konnte das flugzeug in i * dt nicht zum stoppen kommen
    if v_x >= 0.1:
        print("PLANE DID NOT STOP")
        print(f"x: {x}\t step: {i} \t time: {i*dt} \t v_x: {v_x}")
    
    plotter.plot_list_of_points(list_yx)
    plotter.plot_list_of_points(list_tx)
    