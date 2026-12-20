import numpy as np

from ..physics import forces, coefficients, air
from ..application.state import Phase
from ..numerics import plotter


# TODO TEMPORÄR DA INTEGRATOR NOCH NICHT GANZ FERTIG IST
def dgl_euler_step_tmp(f, z, dt, m, F_x, F_y):
    return z + dt * f(z, m, F_x, F_y)

# KOPIERT AUS dgl.py
def f_air(z, m, F_x, F_y):
    x, y, v_x, v_y, theta, omega = z
    
    dxdt = v_x
    dydt = v_y
    v_xdt = F_x/m
    v_ydt = F_y/m
    
    return np.array([dxdt, dydt, v_xdt, v_ydt, np.nan, np.nan])


def test_forces():
    #### load constants into modules ####

    # WICHTIG: HIER WIRD DER HORIZONTALE FLUG GETESTET:
    # F_A = F_G
    # F_W = F_S
    # epsilon = 0
    # alpha < alpha_stall
    # wind = [0 0] m/s
    # rho = 1,225 kg/m^3
    # g = 9,81 m/s^2
    # s = 10m^2
    # v = [50 0] m/s -> gamma = 0
    # m = 1000 kg
    # a_slope = 0,11 1/deg
    # alpha = pitch = 2mg/(rho*V^2*S*a_slope) approx 5,82417 -> wird genau berechnet
    # C_W_parasitic = 0,1
    # C_A = alpha * a_slope approx 0,64065 -> wird genau berechnet
    # b_thrust = 1
    # F_S = 1/2 * rho * V^2 * S * (C_W_parsitic + (C_A^2)/10 ) approx 2159,73065 -> wird genau berechnet

    wind_speed = 0 # es wird nur x-richtung verwendet
    rho = 1.225
    g = 9.81
    s = 10
    v = np.array([50, 0])
    v_betrag = np.linalg.norm(v)
    print("v_betrag ->", v_betrag)
    m = 1000
    a_slope = 0.11

    alpha = (2*m*g)/(rho * v_betrag**2 * s * a_slope)
    print("alpha ->", alpha)
    epsilon = -alpha # con claude korrigiert, weil sonst der schub entlang der horizontalachse und nicht der globalen horizontalen wirkt...

    c_w_parasitic = 0.1
    c_a = alpha * a_slope
    print("c_a ->", c_a)
    b_thrust = 1
    f_s = 0.5 * rho * v_betrag**2 * s * (c_w_parasitic + (c_a**2)/10)
    print("f_s ->", f_s)
    

    forces.set_constants(
        initial_thrust_coefficient=b_thrust,
        max_thrust=f_s,
        epsilon_deg=epsilon,
        wing_area=s,
        gravitational_constant=g,
        roll_friction_coefficient=-1, # not used for this test
        braking_friction_coefficient=-1, # not used for this test
        wind_speed=wind_speed,
        alpha_deg=alpha,
        mass=m
    )
    
    coefficients.set_constants(
        c_A_slope=a_slope,
        c_A_fall_slope=-3,
        alpha_stall=14, # must be higher than alpha
        c_A_flat_drop=0.4,
        delta_c_W_parasitic_flaps=-1, # not used for this test
        delta_c_W_parasitic_landing_gear=-1, # not used for this test
        c_W_parasitic=c_w_parasitic,
        alpha_deg=alpha
    )
    
    air._override_luftdichte(rho)
    
    #### set initial value state vector z ####
    x = 0
    y = 0
    v_x = v[0]
    v_y = v[1]
    theta = np.nan
    omega = np.nan
    
    z = np.array([x, y, v_x, v_y, theta, omega])
    list = []
    
    #### start loop ####
    for _ in range(0, 100000):
        
        coefficients.update_continuous_variables() # currently constant because of constant alpha
        
        forces.update_continuous_variables(
            phase=Phase.AIR,
            v=np.array([z[2], z[3]]),
        )
        # print the calculated values
        # print(z)
        
        # do an tmp euler step and give it the prepared Forces etc for setting the dgls
        
        z = dgl_euler_step_tmp(
            f=f_air,
            z=z,
            dt=0.001,
            m=m,
            F_x=forces.get_f_x(),
            F_y=forces.get_f_y()
        )
        
        
        # save x and y in list of (x,y)
        list.append((z[0],z[1]))
        
     # plot list of (x,y)
    plotter.plot_list_of_points(list)
    
test_forces()