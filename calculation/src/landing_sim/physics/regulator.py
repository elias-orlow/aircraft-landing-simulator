# reguliert den anstellwinkel, den schubfaktor (und später die flaps) in Abhaengigkeit von der Flughoehe y

import numpy as np

class RegulatorState:
    def __init__(self):
        ###### CONSTANT PARAMETER ######
        self.y_alpha_mappings = []          # [{(m, deg)}] list of tuples of (y, alpha) 
        self.y_thrust_mappings = []         # [{(m, -)}] list of tuples of (y, thrust_factor)
        
        ###### DERIVED CONSTANTS ######
        ...
        
        ###### CALCULATED EACH STEP FROM STATE ######
        self.alpha = np.nan                 # [deg]
        self.thrust_factor = np.nan
        
    
state = RegulatorState()

def set_constants(y_alpha_mappings, y_thrust_mappings):

    state.y_alpha_mappings = y_alpha_mappings
    state.y_thrust_mappings = y_thrust_mappings

    _set_derived_constants()

def _set_derived_constants():
    
    # hier mit numpy interp vielleicht die funktion aufbauen, die dann y erhält und alpha und thrust_factor berechnet
    
    pass

def update_continous_variables(y):
    _update_alpha(y)

def _update_alpha(y):
    
    # hier dann die funktion der interpolieren mappings aufrufen und die werte im state updaten
    
    pass

# made for overriding alpha when it has to be constant in testing
def override_alpha():
    pass