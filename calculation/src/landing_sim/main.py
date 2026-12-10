from math import sin

from application import simulation_runner
from numerics import euler, plotter
from test import  *
from test import air_test


def main():
    # TODO: Euler test
    #plotter.plot_list_of_points(euler.dgl_euler_solver(lambda x, y: -sin(x), 0, 1, 0.4, 10))
    air_test.test_air()

if __name__ == "__main__":
    main()
