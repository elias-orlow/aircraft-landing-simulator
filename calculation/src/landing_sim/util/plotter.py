# --- this module can plot functions out of a list of points ---

import matplotlib.pyplot as plt

def plot_list_of_points(list_of_points):
    x_vals = []
    y_vals = []

    for point in list_of_points:
        x_vals.append(point[0])
        y_vals.append(point[1])

    plt.plot(x_vals, y_vals,"o", color="red")
    plt.show()


