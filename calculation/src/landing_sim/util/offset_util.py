import numpy as np


def rotate_offsets(vec_array: np.ndarray, deg: float):
    """
    Rotiert Liste an Punkten um die angegeben Rotation (Im Ursprung).
    """
    
    rad = np.deg2rad(deg)
    
    R = np.array([[np.cos(rad), -np.sin(rad)], [np.sin(rad), np.cos(rad)]])
    
    # mit .T mit einer multiplikation mehrere punkte rotieren
    # mit np.transpose wieder in die ursprüngliche form umwandeln
    return np.transpose(R @ vec_array.T)
    
def rotate_offsets_at(vec_array: np.ndarray, deg: float, origin_x: float, origin_y: float):
    """
    Rotiert Liste and Punkten um die angegebene Rotation um origin_x und origin_y.
    """
    rotated = rotate_offsets(vec_array, deg)
    return rotated + np.array([origin_x, origin_y], dtype=rotated.dtype)

def check_for_level(vec_array: np.array, level):
    """
    Gibt eine Liste an Wahrheitswerten zurueck: True - Liegt unter dem level; False - Liegt nicht unter dem Level.
    """
    
    result = np.zeros(len(vec_array), dtype=bool)
    
    for i, vec in enumerate(vec_array):
        if vec[1] <= level:
            result[i] = True
    
    return result 
    

def shift_to_level(vec_array, level):
    """
    Verschiebt alle Punkte so weit nach oben, dass der unterste Punkt Kontakt mit dem level Niveau hat.
    """
    sorted_indices = np.argsort(vec_array[:, 1])
    sorted_vec_array = vec_array[sorted_indices]
    
    diff = level - sorted_vec_array[0,1]
    
    if diff == 0:
        return vec_array
    
    for vec in vec_array:
        vec[1] += diff
    
    return vec_array
