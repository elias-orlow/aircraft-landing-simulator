import numpy as np
from numpy import ndarray
from ..application.state import Phase
from . import air
from . import coefficients

# TODO Ich würde vorschlagen, dass die geregelten Werte (angle of attack, flap zustand, schubfaktor) müssen in einem weiteren modul berechnet werden, z.b. mit "regulator.py"

class ForcesState:
    def __init__(self) -> None:
        ###### CONSTANT PARAMETER ######
        self.initial_thrust_coefficient = np.nan        # [Einheitslos]
        self.max_thrust = np.nan                        # [N]
        self.epsilon_deg = np.nan                       # thrust angle [deg]
        self.wing_area = np.nan                         # [m^2]
        self.gravitational_constant = np.nan            # [m/s^2]
        self.roll_friction_coefficient = np.nan         # [Einheitslos]
        self.braking_friction_coefficient = np.nan      # [Einheitslos]
        self.wind_speed = np.nan                        # [m/s]
        self.mass = np.nan                              # [kg]
        
        ####### DERIVED CONSTANTS ######                
        self.f_G = np.nan                               # [N]
        self.f_S = np.nan                               # [N]

        ####### CALCULATED EACH STEP FROM STATE ######
        self.alpha_deg = np.nan                         # angle of attack [deg]
        self.theta = np.nan                             # pitch [deg]
        self.gamma = np.nan                             # flight path angle [deg]
        self.phase: Phase = Phase.UNDEFINED             # [Einheitslos]
        self.v_air: ndarray = np.zeros(2)               # [m/s]
        self.v: ndarray = np.zeros(2)                   # [m/s]
        self.f_A = np.nan                               # [N]
        self.f_W = np.nan                               # [N]
        self.f: np.ndarray = np.zeros(2)                # resultierende kraft [N]
        self.f_N  = np.nan                              # [N]
        self.f_B = np.nan                               # [N]
        self.f_RR = np.nan                              # [N]

state = ForcesState()

def get_f_x():
    return state.f[0]

def get_f_y():
    return state.f[1]

def set_constants(
    initial_thrust_coefficient, max_thrust, epsilon_deg, wing_area, gravitational_constant, roll_friction_coefficient, braking_friction_coefficient, wind_speed, alpha_deg, mass
):    
    state.initial_thrust_coefficient = initial_thrust_coefficient
    state.max_thrust = max_thrust
    state.epsilon_deg = epsilon_deg
    state.wing_area = wing_area
    state.gravitational_constant = gravitational_constant
    state.roll_friction_coefficient = roll_friction_coefficient
    state.braking_friction_coefficient = braking_friction_coefficient
    state.wind_speed = wind_speed
    state.alpha_deg = alpha_deg
    state.mass = mass

    # every constant must be set before calculating derived constants
    _set_derived_constants()

def _set_derived_constants():
    state.f_G = state.mass * state.gravitational_constant
    state.f_S = state.max_thrust * state.initial_thrust_coefficient
    return


def update_continuous_variables(phase: Phase, v: ndarray):
    # die reihenfolge dieser methoden ist sehr wichtig, da die späteren update methoden bereits den neuen state benoetigen
    _update_v(v)
    _update_gamma()
    _update_theta()
    _update_phase(phase)
    _update_f_A()
    _update_f_W()
    
    if phase == Phase.GROUND or phase == Phase.CONTACT: 
        _update_f_N()
        _update_f_RR()
        _update_f_B()

    _update_f()
    return    

def _update_v(v):
    state.v_air = v - np.array([state.wind_speed, 0.0])
    state.v = v

def _update_gamma():
    state.gamma = np.rad2deg(np.arctan2(state.v_air[1], state.v_air[0]))

def _update_theta():
    state.theta = state.gamma + state.alpha_deg

def _update_phase(phase: Phase):
    state.phase = phase

def _update_f_N():
    deg = np.deg2rad(state.theta + state.epsilon_deg)
    state.f_N = max(0.0, state.f_G - state.f_A - state.f_S * np.sin(deg))
    
def _update_f_A():
    v = np.linalg.norm(state.v_air)
    rho = air.get_luftdichte()
    state.f_A = 0.5 * rho * v**2 * state.wing_area * coefficients.get_c_A()

def _update_f_W():
    v = np.linalg.norm(state.v_air)
    rho = air.get_luftdichte()
    state.f_W = 0.5 * rho * v**2 * state.wing_area * coefficients.get_c_W()

def _update_f_RR(): 
    state.f_RR = state.roll_friction_coefficient * state.f_N

def _update_f_B():
    state.f_B = state.braking_friction_coefficient * state.f_N

def _update_f():
    theta_epsilon_rad = np.deg2rad(state.theta + state.epsilon_deg)
    gamma_rad = np.deg2rad(state.gamma)
    dir = np.sign(state.v[0])
    
    match state.phase:
        case Phase.UNDEFINED:
            raise ValueError
        
        case Phase.AIR:
            # f_x:
            state.f[0] = state.f_S * np.cos(theta_epsilon_rad) - state.f_A * np.sin(gamma_rad) - state.f_W * np.cos(gamma_rad)
            
            # f_y:
            state.f[1] = state.f_A * np.cos(gamma_rad) + state.f_S * np.sin(theta_epsilon_rad) - state.f_W * np.sin(gamma_rad) - state.f_G
            
        case Phase.GROUND:
            # f_x
            state.f[0] = state.f_S * np.cos(theta_epsilon_rad) - state.f_W - dir * (state.f_RR + state.f_B)
            
            # f_y
            state.f[1] = 0 # noch unklar ob das so clean ist
            
        case Phase.CONTACT:
            # f_x
            state.f[0] = state.f_S * np.cos(theta_epsilon_rad) - state.f_A * np.sin(gamma_rad) - state.f_W * np.cos(gamma_rad) - dir * (state.f_RR + state.f_B)
            
            # f_y
            state.f[1] = state.f_A * np.cos(gamma_rad) + state.f_S * np.sin(theta_epsilon_rad) - state.f_W * np.sin(gamma_rad) - state.f_G
