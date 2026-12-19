# --- this module saves the state of the plane ---
# the state is defined by 4(+2) values:
# x_position, y_position, x_speed, y_speed, (pitch_omega, pitch_acceleration) 
# TODO: Maybe we add a boolean whether the plane is on the ground or not
from enum import Enum;

# changePhase -> undefined

def set_state():
    return

def get_state():
    return

class Phase(Enum):
    UNDEFINED = 0
    AIR = 1
    CONTACT = 2
    GROUND = 3
