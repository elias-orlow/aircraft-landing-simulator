# --- Dieses Modul ist zustaendig fuer die Berechnung von allem,
#     was mit der Zusammensetzung und Temperatur der Luft zu tun hat. ---

# - Vom Nutzer festgelegte Konstanten -
# 1. Starthoehe des Flugzeugs (y_max in m)
# 2. Hoehe der Landebahn (y_min in m)
# 3. Temperatur auf Starthoehe des Flugzeugs (t_max in K)
# 4. Temperatur auf Hoehe der Landebahn (t_min in K)
# 5. Relative Luftfeuchigkeit (varphi von 0.0 bis 1.0)

# - Daraus abgeleitete Konstanten -
# 1. Temperaturaenderungsrate (a in K/m)
# 2. Bezugsluftdruck (p0 in Pa)

# - Feste Konstanten -
# 1. Luftdruck auf Meereshoehe (p_Meer in Pa)
# 2. Standard Temperaturaenderungsrate (a_standard in K/m)
# 3. Molare Masse der Luft (M in kg/mol)
# 4. Erdbeschleunigung (g in m/s^2)
# 5. Universelle Gaskonstante (R in J/(mol * K))
# 6. Konstanten der Formel zur Berechnung des Saettigungsdampfdrucks
#   - Note: Diese haben keine physikalische Bedeutung und kein Formelzeichen
# 7. Spezifische Gaskonstante trockener Luft (R_st in J/(kg * K))
# 8. Spezifische Gaskonstante von Wasserdampf (R_sD in J/(kg * K))

# - Fortlaufend berechnete Werte -
# 1. Temperatur in Abhaengigkeit von der Hoehe des Flugzeugs (T(y) in K)
# 2. Saettigungsdampfdruck in Abhaengigkeit von der Temperatur (p_s(T) in Pa)
# 3. Tatsaechlicher Dampfdruck in Abhaengigkeit von der Temperatur (p_v(T) in Pa)
# 4. Luftdruck in Abhaengigkeit von der Hoehe des Flugzeugs (p(y) in Pa)
# 5. Spezifische Gaskonstante in Abhaengigkeit vom Luftdruck (R_sf(p) in J/(kg * K))
# 6. Die Luftdichte (rho in kg/m^3)
#   - In Abhaengigkeit von: Luftdruck, spezifische Gaskonstante, Temperatur


# - Die festen Konstanten werden als globale "final" oder "const" (gibt es so was in Python) globale Variablen gesetzt -
# - Alle anderen Variablen werden als globale Variablen deklariert, aber ihnen wird noch kein Wert zugewiesen -

# - TODO: Werden Getter-Methoden benoetigt? Falls ja hier einfuegen (z.B. Luftdichte)-

# - Setzt die vom Nutzer festgelegten Konstanten -
def set_user_constants():
    # - rough outline of how this method would look like -
    # 1. die vom Nutzer festgelegten Konstanten setzen
    # 2. die abgeleiteten Konstanten setzen (set_derived_constants())
    return

# - Setzt die vom abgeleiteten Konstanten -
def set_derived_constants():
    # - rough outline of how this method would look like -
    # 1. die vom abgeleiteten Konstanten setzen
    return

# - Aktualisiert die fortlaufenden Groessen -
def update_continuous_variables():
    # - rough outline of how this method would look like -
    # 1. Temperatur aktualisieren
    # 2. Saettigungsdampfdruck aktualisieren
    # 3. Tatsaechlicher Dampfdruck aktualisieren
    # 4. Lufdtruck aktualisieren
    # 5. Spezifische Gaskonstante aktualisieren
    # 6. Luftdichte aktualisieren
    return