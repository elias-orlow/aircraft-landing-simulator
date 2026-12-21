import numpy as np

def f_air(z, m, f_x, f_y):
    """
    Calculates differential equations in the air phase.
    """
    
    x, y, v_x, v_y, theta, omega = z
    
    dxdt = v_x
    dydt = v_y
    v_xdt = f_x/m
    v_ydt = f_y/m
    
    return np.array([dxdt, dydt, v_xdt, v_ydt, np.nan, np.nan])

def f_contact(z, m, f_x, f_y, M, I):
    """
    Calculates differential equations in the contact phase.
    """
    x, y, v_x, v_y, theta, omega = z
    
    dxdt = v_x
    dydt = v_y
    v_xdt = f_x/m
    v_ydt = f_y/m
    thetadt = omega
    omegadt = M/I
    
    return np.array([dxdt, dydt, v_xdt, v_ydt, thetadt, omegadt])

def f_ground(z, m, f_x):
    """
    Calculates differential equations in the ground phase.
    """
    x, y, v_x, v_y, theta, omega = z
        
    dxdt = v_x
    v_xdt = f_x/m
    
    return np.array([dxdt, np.nan, v_xdt, np.nan, np.nan, np.nan])