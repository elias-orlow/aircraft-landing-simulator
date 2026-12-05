import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

#Flugzeugparameter
m = 60000.0
g = 9.81
F_G = m * g
rho = 1.225     #Luftdichte
S = 122.0       #Flügelfläche
epsilon = 0.0       #Neigungswinkel der Triebwerke relativ zur Flugzeuglängsachse


C_L_basis = 1.35        #Auftrieb
C_D_basis = 0.11        #Widerstand
F_S_basis = 25000.0     #Schubkraft
theta_basis = np.radians(1.0)       #Nickwinkel

# Parameter für das Ausrollen auf der Landebahn
mu_brems = 0.25       # Kombinierter Roll-/Bremsreibwert nach dem Aufsetzen

def flugbahn_dgl(zustand, t):
    x, y, Vx, Vy = zustand

    # Geschwindigkeit nicht negativ werden lassen
    Vx = max(Vx, 0.0)

    # Fall A: Am Boden (y <= 0)
    if y <= 0.0 and Vy <= 0.0:
        dxdt = Vx
        dydt = 0.0
        dVydt = 0.0

        if Vx <= 0:
            # Sauberer Stillstand ohne steifen Abfall
            dVxdt = 0.0
        else:
            #Berechnung des Verhaltens nach touch-down
            F_S = -15000.0 if Vx > 1.0 else 0.0
            C_L = 0.25
            C_D = 0.20

            F_A = 0.5 * rho * (Vx**2) * S * C_L
            F_W = 0.5 * rho * (Vx**2) * S * C_D

            F_N = max(F_G - F_A - F_S * np.sin(theta_basis + epsilon), 0.0)
            F_R = mu_brems * F_N

            dVxdt = (1.0 / m) * (F_S * np.cos(theta_basis + epsilon) - F_W - F_R)
            # Nicht über den Stillstand hinaus negativ beschleunigen
            if Vx + dVxdt * 1e-3 < 0.0:
                dVxdt = -Vx / 1e-3

        return [dxdt, dydt, dVxdt, dVydt]

    # Fall B: Noch in der Luft
    V = np.sqrt(Vx**2 + Vy**2)
    gamma = np.arctan2(Vy, max(Vx, 1e-6))

    flare_faktor = np.exp(-max(y, 0.0) / 40.0)
    C_L = C_L_basis + 0.45 * flare_faktor
    C_D = C_D_basis + 0.04 * flare_faktor
    theta = theta_basis + np.radians(5.0) * flare_faktor
    F_S = F_S_basis * (1.0 - flare_faktor)

    F_A = 0.5 * rho * (V**2) * S * C_L
    F_W = 0.5 * rho * (V**2) * S * C_D

    dxdt = Vx
    dydt = Vy
    dVxdt = (1.0 / m) * (F_S * np.cos(theta + epsilon) - F_A * np.sin(gamma) - F_W * np.cos(gamma))
    dVydt = (1.0 / m) * (F_A * np.cos(gamma) + F_S * np.sin(theta + epsilon) - F_W * np.sin(gamma) - F_G)

    return [dxdt, dydt, dVxdt, dVydt]


# Startwerte (x, y, Vx, Vy)
start_zustand = [0.0, 150.0, 75.0, -4.5]
t = np.linspace(0, 90, 2000)


#Ausgeben der Werte
ergebnis = odeint(flugbahn_dgl, start_zustand, t)
X = ergebnis[:, 0]
Y = np.maximum(ergebnis[:, 1], 0.0)   # y nicht unter 0 fallen lassen
Vx = ergebnis[:, 2]

# Plot: Flugbahn und Ausrollstrecke
plt.figure(figsize=(10, 4))
plt.plot(X, Y, label="Flugbahn & Ausrollen", color="blue", linewidth=2)
plt.axhline(0, color="green", linestyle="--", label="Landebahn (y = 0)")

# Aufsetzpunkt und Stillstand markieren
aufsetz_idx = np.argmax(Y == 0.0)
if Y[aufsetz_idx] == 0.0:
    plt.plot(X[aufsetz_idx], 0.0, "ro", label=f"Aufsetzen bei x = {X[aufsetz_idx]:.0f} m")
plt.plot(X[-1], 0.0, "ko", label=f"Stillstand bei x = {X[-1]:.0f} m")

plt.title("Flugzeuglandung inklusive Ausrollstrecke")
plt.xlabel("Distanz x [m]")
plt.ylabel("Höhe y [m]")
plt.grid(True)
plt.legend()
plt.show()
