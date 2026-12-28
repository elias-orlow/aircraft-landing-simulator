# --- this module is the top-level module of the project ---

def run_simulation():
    # - rough outline of how this method would look like -
    
    # 1. retrieve parameters (as JSON) from unity (socket.py)
    # 2. read and clean the parameters and sort them into adequate collections (parameter_processor.py)
    # 3. set the constants gathered from the parameters (e.g. temperature)
    # 4. set the initial state values (state.py)
    # 5. enter the main loop
    #   5.1 run the calculations (physics_controller.py)
    #   5.2 update the state (state.py)
    #   5.3 write the current state to a JSON file (json_writer.py)
    # 6 send the data to unity (socket.py)
    return



# TODO Temporary von FLO
# zu 5. enter the main loop
#   SHOULD SWITCH PHASE?
#   => yes
#       -> new phase
#       -> prepare state for phase (das müsste man vielleicht machen, weil in 
#          der air phase die winkelgeschwindigkeit etc nicht gesetzt wird und
#          z.B. theta gar nicht im zustand geupdated wird)
#       -> ...
#   => no
#       -> nothing
#
#   UPDATE_CONTINOUS_VARIABLES
#
#   MATCH PHASE:
#   => air
#       -> f = lambda z: f_air(z, m, fx, fy, M, I)
#   => contact
#       -> ...
#   => ground
#       -> ...
#   => undefined 
#       -> raise valueerror
#
#   => finished
#       -> break
#
#   FOLGEZUSTAND BERECHNEN MIT EULER STEP
