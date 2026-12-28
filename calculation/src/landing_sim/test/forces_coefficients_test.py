import numpy as np

from landing_sim.physics import forces, coefficients, air, regulator
from landing_sim.application.state import Phase
from landing_sim.numerics import dgl, euler
from landing_sim.util import plotter

def test_horizontal_flight():
    """
    Testet die Module 'forces' und 'coefficients' auf Plausibilitaet. Dazu werden die Konstanten so bestimmt, dass sich die Vertikalen und Horizontalen Kraftvektoren aufheben und keine Änderung in der Geschwindigkeit auftritt. Somit sollte sich das Flugzeug im horizontalen Flug befinden, in dem es keine Höhe verliert oder gewinnt. Es muss gelten: f_a = f_g, f_s = f_w. Die Berechnung des Anstellwinkels alpha und der Schubkraft f_s wurde vorab bestimmt und kommen nicht aus der Simulation.
    
    1) Es wird getestet, ob bei einer Flugweite von 5000m die y Position um weniger als 0,1 Meter abweicht.
    
    2) Es wird getestet, ob die x-Geschwindigkeit von v_x = 50 m/s über diesen zeitraum im Durchschnitt gleich bleibt, sodass die x Position nach 100000 Schritten (dt=0.001) um weniger als 0,1 Meter vom erwarteten x Wert (5000m) abweicht.
    """
    
    # Notizen vorab
    # F_A = F_G
    # F_W = F_S
    # wind = [0 0] m/s
    # rho = 1,225 kg/m^3
    # g = 9,81 m/s^2
    # s = 10m^2
    # v = [50 0] m/s -> gamma = 0
    # m = 1000 kg
    # a_slope = 0,11 1/deg
    # alpha = pitch = 2mg/(rho*V^2*S*a_slope) approx 5,82417 -> wird genau berechnet
    # epsilon = -alpha (damit der kraftvektor von F_s bei einem pitch von alpha genau in x richtung zeigt)
    # alpha_stall = 15
    # alpha < alpha_stall
    # C_W_parasitic = 0,1
    # C_A = alpha * a_slope approx 0,64065 -> wird genau berechnet
    # b_thrust = 1
    # F_S = 1/2 * rho * V^2 * S * (C_W_parsitic + (C_A^2)/10 ) approx 2159,73065 -> wird genau berechnet

    ###################
    # SETUP CONSTANTS #
    ###################
    
    wind_speed = 0 # es wird nur x-richtung verwendet                   # [m/s]
    rho = 1.225 # hier als konstant angenommen                          # [kg/m^3]
    g = 9.81                                                            # [m/s^2]
    s = 10                                                              # [m^2]
    v_start = np.array([50, 0])                                         # [m/s]
    v_betrag = np.linalg.norm(v_start)                                  # [m/s]
    print("v_betrag ->", v_betrag)
    m = 1000                                                            # [kg]
    a_slope = 0.11                                                      # [1/deg]
    alpha = (2*m*g)/(rho * v_betrag**2 * s * a_slope)                   # [deg]
    print("alpha ->", alpha)
    epsilon = -alpha                                                    # [deg]
    alpha_stall = 15                                                    # [deg]
    c_w_parasitic = 0.1                                                 # [-]
    c_a = alpha * a_slope                                               # [-]
    print("c_a ->", c_a)
    b_thrust = 1                                                        # [-]
    f_s = 0.5 * rho * v_betrag**2 * s * (c_w_parasitic + (c_a**2)/10)   # [N]
    print("f_s ->", f_s)
    
    ##################################
    # SET CONSTANTS IN GLOBAL MODULE #
    ##################################
    
    air.override_luftdichte(rho)
    
    regulator.override_alpha(alpha)
    
    regulator.override_thrust_factor(b_thrust)
    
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
        roll_friction_coefficient=-1, # not used for this test
        braking_friction_coefficient=-1, # not used for this test
        wind_speed=wind_speed,
        mass=m
    )
            
    #######################
    # CREATE STATE VECTOR #
    #######################                                                                    
    
    x = 0
    y = 0
    v_x = v_start[0]
    v_y = v_start[1]
    theta = np.nan
    omega = np.nan
    
    z = np.array([x, y, v_x, v_y, theta, omega])
    
   
    #########################
    # START LOOP WITH EULER #
    #########################
    
    list = []
    steps = 100000
    dt = 0.001
    
    for _ in range(0, steps):
        
        x, y, v_x, v_y, theta, omega = z
        
        ### update continuous variables ###
        coefficients.update_continuous_variables() # currently constant because of constant alpha
        
        forces.update_continuous_variables(
            phase=Phase.AIR,
            v=z[2:4],
        )
        
        ### prepare f for correct phase (so the correct dgl is used) ###
        f = lambda z:  dgl.f_air(
            z=z,
            m=m,
            f_x=forces.get_f_x(),
            f_y=forces.get_f_y()
        )
        
        ### do an euler step ###
        z = euler.step(f, z, dt)

        ### update list of points in 2D space ###
        list.append((x, y))
        
    ###################    
    # EVALUATE RESULT #
    ###################
            
    last = len(list) - 1
    p_first = list[0]
    p_last = list[last]
    x0, y0 = p_first
    x_last, y_last = p_last
    expected_x_last = v_start[0] * dt * steps
    print(f"P0: {p_first}   P{last}: {p_last}")
    print(f"Difference x: {x_last - x0}")
    print(f"Expected x: {expected_x_last}")
    assert(np.abs(x_last - expected_x_last) < 0.1)
    
    print(f"Difference y: {y_last - y0}")
    assert(np.abs(y_last - y0) < 0.1 )
    
    print("TEST FINSIHED SUCCESSFULLY!!!")