import numpy as np

from landing_sim.physics import regulator
from landing_sim.util import plotter

def test_alpha():
    """
    Aktuell noch kein richtiger Test mit assertions. Es werden testweise Mappings zu y-alpha und y-thrust_factor erzeugt und anschließend geplottet. Somit kann visuell festgestellt werden, ob die interpolation richtig funktioniert.
    """
    
    regulator.set_constants(
        y_thrust_mappings=[(0, 0), (100, 100)],
        y_alpha_mappings=[(0, 13), (50, 5), (100, 5)]
    )
    
    range = np.linspace(0, 100, 200)
    
    points = []
    for i in range:
        regulator.update_continous_variables(i)
        points.append((i, regulator.get_alpha()))
        
    # TODO plotter.plot_list_of_points(points)
        
    