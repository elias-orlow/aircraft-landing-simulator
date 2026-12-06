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

