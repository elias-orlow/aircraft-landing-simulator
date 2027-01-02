# --- this module can plot functions out of a list of points ---

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def plot_list_of_points(list_of_points):
    x_vals = []
    y_vals = []

    for point in list_of_points:
        x_vals.append(point[0])
        y_vals.append(point[1])

    plt.plot(x_vals, y_vals,"o", color="red")
    plt.show()
    
def show_live_plot(
    sequence_of_point_lists,
    xlim0,
    xlim1,
    ylim0,
    ylim1,
    camera_follow_plane,
    sequence_of_times=None,
    sequence_of_speed=None
):
    
    ## Figur und Achsen anlegen
    fig, ax = plt.subplots()
    ax.set_xlim(xlim0, xlim1)
    ax.set_ylim(ylim0, ylim1)
    ax.set_aspect("equal")
    ax.axhline(0, color="k")

    ## Leerer Scatter-Plot (Punkte ohne Verbindungslinien)
    scat = ax.scatter([], [])
    time_label = ax.text(
        0.02, 0.98, "", transform=ax.transAxes, ha="left", va="top"
    )
    speed_label = ax.text(
        0.02, 0.02, "", transform=ax.transAxes, ha="left", va="bottom"
    )

    ## Nächsten Frame aus der Liste setzen
    def update(i):
        pts = np.array(sequence_of_point_lists[i])
        scat.set_offsets(pts)
        if sequence_of_times is not None:
            time_label.set_text(f"t = {sequence_of_times[i]:.2f} s")
        if sequence_of_speed is not None:
            speed_label.set_text(f"v = {sequence_of_speed[i]:.2f} m/s")
        
        
        if camera_follow_plane:
            zoom = 10    
            cx = pts[:, 0].mean()
            cy = pts[:, 1].mean()
            ax.set_xlim(cx - zoom, cx + zoom)
            ax.set_ylim(cy - zoom, cy + zoom)
            
        return scat, time_label, speed_label

    ## Animation starten und Fenster öffnen
    anim = FuncAnimation(fig, update, frames=len(sequence_of_point_lists), interval=1)
    plt.show()
    
