import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from landing_sim.physics import forces, coefficients, air, regulator
from landing_sim.application.state import Phase
from landing_sim.numerics import dgl, euler
from landing_sim.util import offset_util

def test_temp():
    
    ###################
    # SETUP CONSTANTS #
    ###################
    
    # das wurde (wie das meiste hier) aus dem horizontal flight test kopiert
    
    wind_speed = 0 # es wird nur x-richtung verwendet                   # [m/s]
    rho = 1.225 # hier als konstant angenommen                          # [kg/m^3]
    g = 9.81                                                            # [m/s^2]
    s = 10                                                              # [m^2]
    v_start = np.array([50, 0])                                         # [m/s]
    v_betrag = np.linalg.norm(v_start)                                  # [m/s]
    print("v_betrag ->", v_betrag)
    m = 1000                                                            # [kg]
    a_slope = 0.11                                                      # [1/deg]
    alpha = (2*m*g)/(rho * v_betrag**2 * s * a_slope)                   # [deg]
    print("alpha ->", alpha)
    epsilon = -alpha                                                    # [deg]
    alpha_stall = 15                                                    # [deg]
    c_w_parasitic = 0.1                                                 # [-]
    c_a = alpha * a_slope                                               # [-]
    print("c_a ->", c_a)
    f_s = 0.5 * rho * v_betrag**2 * s * (c_w_parasitic + (c_a**2)/10)   # [N]
    print("f_s ->", f_s)
    
    ##################################
    # SET CONSTANTS IN GLOBAL MODULE #
    ##################################
    
    air.override_luftdichte(rho)
    
    # Diese Werte wurden von einer KI erstellt, um eine möglichst realistische nachbildung von anstellwinkel / schubfaktor zu höhenverhältnissen zu bekommen (würde in der realität von einem piloten gesteuert werden).
    regulator.set_constants(
        y_alpha_mappings=[(150, alpha), (15, alpha), (5, alpha + 0.7), (0, alpha + 3.2)],
        y_thrust_mappings=[(150, 0.76), (15, 0.76), (5, 0.3), (0, 0.0)]
    )
    
    coefficients.set_constants(
        c_A_slope=a_slope,
        c_A_fall_slope=-3,
        alpha_stall=alpha_stall,
        c_A_flat_drop=0.4,
        delta_c_W_parasitic_flaps=-1, # not used for this test
        delta_c_W_parasitic_landing_gear=-1, # not used for this test
        c_W_parasitic=c_w_parasitic,
    )
    
    forces.set_constants(
        max_thrust=f_s,
        epsilon_deg=epsilon,
        wing_area=s,
        gravitational_constant=g,
        roll_friction_coefficient=-1, # not used for this test
        braking_friction_coefficient=-1, # not used for this test
        wind_speed=wind_speed,
        mass=m
    )
            
    #######################
    # CREATE STATE VECTOR #
    #######################                                                                    
    
    x = 0
    y = 150
    v_x = v_start[0]
    v_y = v_start[1]
    theta_contact = np.nan
    omega = np.nan
    
    z = np.array([x, y, v_x, v_y, theta_contact, omega])
    
    ########################
    # CREATE OFFSET POINTS #
    ########################
    
    # beispiel cessna
    offset_vecs = np.array([
        [1.1, 0.0],     # vorne
        [0.2, -0.9],    # fahrwerk vorne
        [-1.4, -0.9],   # fahrwerk hinten
        [-7.2, 0.0],    # hinten
    ])
    
    
    #########################
    # START LOOP WITH EULER #
    #########################
    
    list = []
    steps = 2000
    dt = 0.04
    camera_follow_plane_x = True
    
    for i in range(0, steps):
        
        x, y, v_x, v_y, theta_contact, omega = z
        
        ### update continuous variables ###
        regulator.update_continous_variables(
            y=y
        )
        
        coefficients.update_continuous_variables() # currently constant because of constant alpha
        
        forces.update_continuous_variables(
            phase=Phase.AIR,
            v=z[2:4],
        )
        
        ### calculate contact points with offset ###
        rotated_offsets = offset_util.rotate_offsets_at(
            vec_array=offset_vecs,
            deg=forces.get_theta(),
            origin_x=x,
            origin_y=y
        )
        
        ### check if contact points touch ground ###
        offset_contact = offset_util.check_for_level(rotated_offsets, 0)
        
        if np.any(offset_contact):
            print(f"CONTACT {offset_contact}")
            print(rotated_offsets)
            break
            
        
        ### update list of points in 2D space ###
        list.append([v for v in rotated_offsets])
        
        ### prepare f for correct phase (so the correct dgl is used) ###
        f = lambda z:  dgl.f_air(
            z=z,
            m=m,
            f_x=forces.get_f_x(),
            f_y=forces.get_f_y()
        )
        
        ### do an euler step ###
        z = euler.step(f, z, dt)

        
        
    ## Figur und Achsen anlegen
    fig, ax = plt.subplots()
    ax.set_xlim(0, 3100)
    ax.set_ylim(0, 400)
    ax.set_aspect("equal")
    ax.axhline(0, color="k")

    ## Leerer Scatter-Plot (Punkte ohne Verbindungslinien)
    scat = ax.scatter([], [])

    ## Nächsten Frame aus der Liste setzen
    def update(i):
        pts = np.array(list[i])
        scat.set_offsets(pts)
        
        if camera_follow_plane_x:    
            cx = pts[:, 0].mean()    # Mitte der echten Punkte (ohne die ±20-m-Hilfspunkte)
            ax.set_xlim(cx - 30, cx + 30)
            ax.set_ylim(-2, 58)
            
        return (scat,)

    ## Animation starten und Fenster öffnen
    anim = FuncAnimation(fig, update, frames=len(list), interval=1)
    plt.show()