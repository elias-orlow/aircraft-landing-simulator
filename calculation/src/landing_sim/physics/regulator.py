# reguliert den anstellwinkel, den schubfaktor (und später die flaps) in Abhaengigkeit von der Flughoehe y

import numpy as np

class RegulatorState:
    def __init__(self):
        ###### CONSTANT PARAMETER ######
        self.y_alpha_mappings = []          # [{(m, deg)}] list of tuples of (y, alpha) 
        self.y_thrust_mappings = []         # [{(m, -)}] list of tuples of (y, thrust_factor)
        
        ###### DERIVED CONSTANTS ######
        
        # for np.interp of alpha function
        self.xp_alpha = []
        self.fp_alpha = []
        
        # for np.interp of thrust function
        self.xp_thrust = []
        self.fp_thrust = []
        
        ###### CALCULATED EACH STEP FROM STATE ######
        self.alpha = np.nan                 # [deg]
        self.thrust_factor = np.nan         # [-]
        
    
state = RegulatorState()

def get_alpha():
    return state.alpha

def get_thrust_factor():
    return state.thrust_factor

def set_constants(y_alpha_mappings, y_thrust_mappings):
    state.y_alpha_mappings = sorted(y_alpha_mappings, key=lambda x: x[0])
    state.y_thrust_mappings = sorted(y_thrust_mappings, key=lambda x: x[0])
    _set_derived_constants()

def _set_derived_constants():
    y_alpha, alpha = zip(*state.y_alpha_mappings)
    state.xp_alpha = list(y_alpha)
    state.fp_alpha = list(alpha)
    
    y_thrust, thrust_factor = zip(*state.y_thrust_mappings)
    state.xp_thrust = list(y_thrust)
    state.fp_thrust = list(thrust_factor)

def update_continous_variables(y):
    _update_alpha(y)
    _update_thrust_factor(y)
    
def update_continous_variables(y, alpha):
    _update_alpha_contact(alpha)
    _update_thrust_factor(y)

def _update_alpha_contact(alpha):
    state.alpha = alpha

def _update_alpha(y):
    # just for clarification, the y-position in the interpolation is the x variable, f(x) is alpha
    x = y
    state.alpha = np.interp(x=x, xp=state.xp_alpha, fp=state.fp_alpha)

def _update_thrust_factor(y):
    # see comment in _update_alpha
    x = y
    state.thrust_factor = np.interp(x=x, xp=state.xp_thrust, fp=state.fp_thrust)
    
# made for overriding thrust_factor when it has to be constant in testing
def override_thrust_factor(thrust_factor):
    state.thrust_factor = thrust_factor

# made for overriding alpha when it has to be constant in testing
def override_alpha(alpha):
    state.alpha = alpha