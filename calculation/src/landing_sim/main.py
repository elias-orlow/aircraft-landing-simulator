from math import sin

from application import simulation_runner
from numerics import euler, plotter

def main():
    # TODO: Euler test
    #plotter.plot_list_of_points(euler.dgl_euler_solver(lambda x, y: -sin(x), 0, 1, 0.4, 10))
    simulation_runner.run_simulation()


if __name__ == "__main__":
    main()
