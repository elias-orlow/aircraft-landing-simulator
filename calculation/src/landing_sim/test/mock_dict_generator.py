from landing_sim.application.state import Phase
import numpy as np
# only temporary for testing - ai generated
def generate() -> dict:
    return {
        # Luftmodell
        "user_y_max": 150.0,  # [m] obere Modellhoehe und Startflughoehe
        "user_y_min": 0.0,  # [m] Hoehe der Landebahn
        "user_t_max": 287.175,  # [K] Temperatur auf 150 m bei 6.5 K/km Abkuehlung
        "user_t_min": 288.15,  # [K] Temperatur auf Landebahnniveau (15 degC)
        "user_varphi": 0.75,  # [-] relative Luftfeuchtigkeit

        # Hoehenabhaengige Vorgaben: (Hoehe [m], Anstellwinkel [deg])
        "y_alpha_mappings": [
            (0.0, 8.0),  # [m, deg] Anstellwinkel nahe der Landebahn
            (2.0, 7.0),  # [m, deg] geringerer Anstellwinkel fuer eine haertere Landung
            (5.0, 10.0),  # [m, deg] moderates Abfangen vor dem Aufsetzen
            (15.0, 5.0),  # [m, deg] Anstellwinkel fuer den Sinkflug
            (150.0, 5.0),  # [m, deg] Startwert im Sinkflug
        ],
        # Hoehenabhaengige Vorgaben: (Hoehe [m], Schubfaktor [-])
        "y_thrust_mappings": [
            (0.0, 0.0),  # [m, -] im Roll-/Bremslauf kein Schub
            (2.0, 1.0),  # [m, -] reduzierter Schub bei 2 m
            (5.0, 1.0),  # [m, -] minimaler Schub beim Abfangen
            (15.0, 1.0),  # [m, -] reduzierter Schub im Sinkflug
            (150.0, 0.3),  # [m, -] Startwert im Sinkflug
        ],

        # Aerodynamische Koeffizienten
        "c_A_slope": 0.11,  # [1/deg] Auftriebsanstieg pro Anstellwinkelgrad
        "c_A_fall_slope": -3.0,  # [1/deg] Auftriebsabfall hinter dem Stallwinkel
        "alpha_stall": 15.0,  # [deg] Stall-Anstellwinkel
        "c_A_flat_drop": 0.4,  # [-] Anteil des Auftriebsbeiwerts nach dem Stall
        "delta_c_W_parasitic_flaps": 0.0,  # [-] keine zusaetzliche Klappen-Schleppwirkung
        "delta_c_W_parasitic_landing_gear": 0.0,  # [-] keine zusaetzliche Fahrwerk-Schleppwirkung
        "c_W_parasitic": 0.1,  # [-] parasitaerer Widerstandsbeiwert aus den Tests

        # Kraeftemodell
        "max_thrust": 2841.8,  # [N] ca. 2.16 kN bei Schubfaktor 0.76 wie im Landetest
        "epsilon_deg": -5.824,  # [deg] Schubwinkel kompensiert den Reiseflug-Anstellwinkel
        "wing_area": 10.0,  # [m^2] Fluegelflaeche aus den Flugtests
        "gravitational_constant": 9.81,  # [m/s^2] Erdbeschleunigung
        "roll_friction_coefficient": 0.02,  # [-] Rollreibungsbeiwert aus dem Kontakt-/Bremstest
        "braking_friction_coefficient": 0.25,  # [-] Bremsreibungsbeiwert aus dem Kontakt-/Bremstest
        "wind_speed": 0.0,  # [m/s] kein Wind wie in den Tests
        "mass": 1000.0,  # [kg] Flugzeugmasse aus den Tests

        # Vereinfachtes Traegheitsmodell fuer die Kontaktphase
        "length": 14.0,  # [m] Flugzeuglaenge aus dem Kontakt-Test

        # Anfangszustand z = (x, y, v_x, v_y, theta, omega)
        "x": 0.0,  # [m] Startposition entlang der Landebahn
        "y": 150.0,  # [m] Start auf der oberen Modellhoehe
        "v_x": 50.0,  # [m/s] horizontale Startgeschwindigkeit aus dem Flugtest
        "v_y": -15.0,  # [m/s] negative Vertikalgeschwindigkeit: Sinkflug zur Landebahn
        "theta": 0.113,  # [deg] Flugzeugneigung passend zu alpha=5.824 deg und gamma~-5.711 deg
        "omega": 0.0,  # [deg/s] anfangs keine Nickrotation

        # Simulationssteuerung
        "phase": Phase.AIR,  # [-] Simulation beginnt in der Flugphase
        "dt": 0.001,  # [s] kleiner Zeitschritt wie in den Bodentests
        "max_steps": 100_000,  # [Schritte] maximal 100 s Simulationszeit
        
        "offset_vecs": np.array([
            [6.5,  0.9],    # vorne
            [4.8, -0.9],    # fahrwerk vorne
            [-2.0, -0.9],   # fahrwerk hinten
            [-7.5,  0.9],   # hinten
        ])
    }
