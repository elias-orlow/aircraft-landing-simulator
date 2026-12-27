import numpy as np
from landing_sim.util import offset_util, plotter

def test_rotation():
    vec_array  = np.array([[1.0, 0.0], [-1.0, 0.0], [0.0, -1.0], [0.0, 1.0], ])
    
    rotated = offset_util.rotate_offsets(vec_array, 45)
    
    list = []
    for vec in vec_array:
        list.append(vec)
    for vec in rotated:
        list.append(vec)
    
    # TODO plotter.plot_list_of_points(list)
    

def test_shift_offset():
    vec_array  = np.array([[1.0, 0.0], [-1.0, 0.0], [0.0, -1.0], [0.0, 1.0], ])
    
    list = []
    for vec in vec_array:
        list.append(vec.copy())
    
    vec_array_new = offset_util.shift_to_level(vec_array, 10)
    
    for vec in vec_array_new:
        list.append(vec)
    
    # TODO plotter.plot_list_of_points(list)
    
    