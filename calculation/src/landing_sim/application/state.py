from enum import Enum;

# --- this module saves the state of the plane ---
# the state is defined by 4(+2) values:
# x_position, y_position, x_speed, y_speed, (pitch_omega, pitch_acceleration) 

# TODO: Maybe we add a boolean whether the plane is on the ground or not


# TODO: Am besten alle values in einem np.array speichern. Das kann man dann in jedem Zeitschritt euler übergeben (oder rk4, aber das ist aktuell noch nicht funktionsbereit glaube ich)

# TODO: Ich glaube fast wir brauchen den state hier gar nicht direkt um den state zu speichern. man könnte aber hier hilfsmethoden definieren, die den state beim phasenwechsel vorbereiten

# state = np.array([x, y, vx, vy, theta, omega])

def set_state():
    return

def get_state():
    return

class Phase(Enum):
    UNDEFINED = 0
    AIR = 1
    CONTACT = 2
    GROUND = 3
    FINISHED = 4
