import numpy as np
from numpy import ndarray

from landing_sim.physics import regulator

class CoefficientsState:
    def __init__(self):
        ###### CONSTANT PARAMETER ######
        self.c_A_slope = np.nan                         # [Einheitslos]
        self.c_A_fall_slope = np.nan                    # [Einheitslos]
        
        self.alpha_stall = np.nan                       # [deg]
        self.c_A_flat_drop = np.nan                     # [%]
        
        self.delta_c_W_parasitic_flaps = np.nan         # [Einheitslos]
        self.delta_c_W_parasitic_landing_gear = np.nan  # [Einheitslos]
        self.c_W_parasitic = np.nan                     # [Einheitslos]

        ####### DERIVED CONSTANTS ######                
        self.c_A_max = np.nan                           # [Einheitslos]
        self.c_A_flat = np.nan                          # [Einheitslos]
        self.alpha_flat = np.nan                        # [Einheitslos]
        
        
        ####### CALCULATED EACH STEP FROM STATE ######
        self.alpha_deg = np.nan                         # angle of attack [deg]
        
        # alpha ist aktuell noch konstant, aber wird bald abhängig von y
        
        self.c_A = np.nan                               # [Einheitslos]
        self.c_W = np.nan                               # [Einheitslos]


state = CoefficientsState()

def get_c_A():
    return state.c_A

def get_c_W():
    return state.c_W

def set_constants(
    c_A_slope, c_A_fall_slope, alpha_stall, c_A_flat_drop, delta_c_W_parasitic_flaps, delta_c_W_parasitic_landing_gear, c_W_parasitic,
):
    state.c_A_slope = c_A_slope
    state.c_A_fall_slope = c_A_fall_slope
    state.alpha_stall = alpha_stall
    state.c_A_flat_drop = c_A_flat_drop
    state.delta_c_W_parasitic_flaps = delta_c_W_parasitic_flaps
    state.delta_c_W_parasitic_landing_gear = delta_c_W_parasitic_landing_gear
    state.c_W_parasitic = c_W_parasitic
    
    _set_derived_constants()


def _set_derived_constants():
    state.c_A_max = state.alpha_stall * state.c_A_slope # Annahme: Alpha läuft durch Ursprung
    state.c_A_flat = state.c_A_max * state.c_A_flat_drop
    state.alpha_flat = state.alpha_stall + (state.c_A_max - state.c_A_flat) / state.c_A_fall_slope

def update_continuous_variables():
    # y = s[1] -> damit dann später alpha regeln
    _update_alpha()
    _update_c_A()
    _update_c_W()
    
def _update_alpha():
    state.alpha_deg = regulator.get_alpha()

def _update_c_A():
    if state.alpha_deg < state.alpha_stall:
        state.c_A = state.alpha_deg * state.c_A_slope
    elif state.alpha_stall <= state.alpha_deg and state.alpha_deg < state.alpha_flat:
        state.c_A = state.c_A_max + state.c_A_fall_slope * (state.alpha_deg - state.alpha_stall)
    elif state.alpha_flat <= state.alpha_deg:
        state.c_A = state.c_A_flat
    else:
        raise ValueError
    
def _update_c_W():
    # hier später flap und landinggear parsitic drag einfügen
    state.c_W = (state.c_A**2 / 10) + state.c_W_parasitic # + state.delta_c_W_parasitic_flaps ...