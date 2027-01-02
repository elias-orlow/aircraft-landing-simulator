# --- this module is the top-level module of the project ---
import numpy as np

from landing_sim.physics import physics_controller
from landing_sim.application import state
from landing_sim.application.state import Phase
from landing_sim.test import mock_dict_generator
from landing_sim.util import plotter
def run_simulation():
    # - rough outline of how this method would look like -
    
    # 1. retrieve parameters (as JSON) from unity (socket.py)
    
    # 2. read and clean the parameters and sort them into adequate collections (parameter_processor.py)
    config_dict = mock_dict_generator.generate()
    # 3. set the constants gathered from the parameters (e.g. temperature)
    physics_controller.set_physical_constants(config_dict)
    
    # 4. set the initial state values (state.py)
    z = state.create_initial_state(config_dict)
    
    # 5. enter the main loop
    max_steps = config_dict["max_steps"]
    dt = config_dict["dt"]
    phase = config_dict["phase"]
    result = []
    
    for i in range(0, max_steps):
        t = dt * i
        #   5.1 run the calculations (physics_controller.py)
        #   5.2 update the state
        z, phase, log_data = physics_controller.run_physics_calculations(z, dt, phase, t)
    
        #   5.3 write the current state to a JSON file (json_writer.py)
        result.append(log_data)
        
        if phase == Phase.FINISHED:
            break
    
    # 6 send the data to unity (socket.py)
    result_sequence_contact_points = []
    result_sequence_times = []
    result_sequence_speed = []
    result_xt = []
    result_yt = []
    for (i, log_data) in enumerate(result):
        if i%30 == 0:
            result_sequence_contact_points.append(log_data[7])
            result_sequence_times.append(log_data[0])
            v = np.linalg.norm(np.array([log_data[3], log_data[4]]))
            result_sequence_speed.append(v)
        result_xt.append((log_data[0], log_data[1]))
        result_yt.append((log_data[0], log_data[2]))
    
    plotter.plot_list_of_points(result_xt)
    plotter.plot_list_of_points(result_yt)
    
    plotter.show_live_plot(
        result_sequence_contact_points,
        0,3000,
        -5,150,
        False,
        sequence_of_times=result_sequence_times,
        sequence_of_speed=result_sequence_speed,
    )
    