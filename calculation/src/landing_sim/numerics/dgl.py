import numpy as np
from ..application.state import Phase

# TODO Noch nicht fertig. Hier ist das aktuell

def f_air(z, m, f_x, f_y):
    x, y, v_x, v_y, theta, omega = z
    
    dxdt = v_x
    dydt = v_y
    v_xdt = f_x/m
    v_ydt = f_y/m
    
    return np.array([dxdt, dydt, v_xdt, v_ydt, np.nan, np.nan])

def f_contact(z, m, f_x, f_y, M, I):
    x, y, v_x, v_y, theta, omega = z
    
    dxdt = v_x
    dydt = v_y
    v_xdt = f_x/m
    v_ydt = f_y/m
    thetadt = omega
    omegadt = M/I
    
    return np.array([dxdt, dydt, v_xdt, v_ydt, thetadt, omegadt])

def f_ground(z, m, f_x):
    x, y, v_x, v_y, theta, omega = z
        
    dxdt = v_x
    v_xdt = f_x/m
    
    return np.array([dxdt, np.nan, v_xdt, np.nan, np.nan, np.nan])