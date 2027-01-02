# kapselt die offset berechnung
import numpy as np
from numpy import ndarray

from landing_sim.application.state import Phase
from landing_sim.util import offset_util

class OffsetState:
    def __init__(self) -> None:
        ###### CONSTANT PARAMETER ######
        self.offset_vecs = None             # [m]
                            
        ####### CALCULATED EACH STEP FROM STATE ######
        self.rotated_offsets = None         # [m]
        self.contact_index = None           # [-]
        self.y_shift_difference = 0.0       # [m]
        
state = OffsetState()

def get_rotated_offsets():
    return state.rotated_offsets

def get_y_shift_difference():
    return state.y_shift_difference

def get_contact_index():
    return state.contact_index

def set_constants(offset_vecs: ndarray):
    state.offset_vecs = offset_vecs

def update_continous_variables(phase, x, y, theta):
    _update_rotated_offsets(x, y, theta)
    if phase == Phase.CONTACT or phase == Phase.GROUND:
        _update_contact_index_and_shift()
    
def _update_rotated_offsets(x, y, theta):
    state.rotated_offsets = offset_util.rotate_offsets_at(
        vec_array=state.offset_vecs,
        deg=theta,
        origin_x=x,
        origin_y=y
    )
    
def _update_contact_index_and_shift():
    state.y_shift_difference = -np.min(state.rotated_offsets[:, 1])
    state.rotated_offsets = offset_util.shift_to_level(state.rotated_offsets, 0.0)
    
    where_contact_vec = offset_util.check_for_level(state.rotated_offsets, 0.0)
    indices_contact = np.flatnonzero(where_contact_vec)
    state.contact_index = indices_contact[0]

    