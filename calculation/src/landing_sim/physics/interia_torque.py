# hier wird das drehmoment berechnet. außerdem wird (wie man an dem namen erkennt) das traegheitsmoment berechnet. Damit kann dann in der dgl fuer die contact phase die beschleunigung verwendet werden, um die rotation zu bestimmen.

import numpy as np

class InertiaTorqueState:
    def __init__(self):
        ###### CONSTANT PARAMETER ######
        self.m = np.nan     # [kg]
        self.l = np.nan     # [m]
        
        ####### DERIVED CONSTANTS ######
        self.I = np.nan     # [kg*m^2]
        
        
        ####### CALCULATED EACH STEP FROM STATE ######
        self.M = np.nan     # [Nm]
        
    
state = InertiaTorqueState()

def get_M():
    return state.M

def get_I():
    return state.I

def set_constants(mass, length):
    state.m = mass
    state.l = length
    _set_derived_constants()

def _set_derived_constants():
    state.I = (1/12) * state.m * state.l**2

def update_continous_variables(s: np.ndarray, s_force_point: np.ndarray, f_vec: np.ndarray):
    # s ist hier der positionsvektor jeweils von dem schwerpunkt (s) und dem punkt, in dem die kraft wirkt (s_force_point)
    # r_vec zeigt vom schwerpunkt zum kraftpunkt
    r_vec = s_force_point - s
    _update_M(r_vec, f_vec)

def _update_M(r_vec, f_vec):
    state.M = r_vec[0] * f_vec[1] - r_vec[1] * f_vec[0]

