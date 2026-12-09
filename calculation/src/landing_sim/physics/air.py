import math

# --- Dieses Modul ist zustaendig fuer die Berechnung von allem,
#     was mit der Zusammensetzung und Temperatur der Luft zu tun hat. ---

# - Vom Nutzer festgelegte Konstanten -
# 1. Starthoehe des Flugzeugs (y_max in m)
y_max: float
# 2. Hoehe der Landebahn (y_min in m)
y_min: float
# 3. Temperatur auf Starthoehe des Flugzeugs (t_max in K)
t_max: float
# 4. Temperatur auf Hoehe der Landebahn (t_min in K)
t_min: float
# 5. Relative Luftfeuchigkeit (varphi von 0.0 bis 1.0)
varphi: float


# - Daraus abgeleitete Konstanten -
# 1. Temperaturaenderungsrate (a in K/m)
a: float
# 2. Bezugsluftdruck (p0 in Pa)
p0: float

# - Feste Konstanten -
# 1. Luftdruck auf Meereshoehe (p_Meer in Pa)
p_Meer: int =  101_325
# 2. Standard Temperaturaenderungsrate (a_standard in K/m)
a_standard: float = 0.0065
# 3. Molare Masse der Luft (M in kg/mol)
M: float = 0.02896
# 4. Erdbeschleunigung (g in m/s^2)
g: float = 9.807
# 5. Universelle Gaskonstante (R in J/(mol * K))
R: float = 8.314
# 6. Konstanten der Formel zur Berechnung des Saettigungsdampfdrucks (sdd)
#   - Note: Diese haben keine physikalische Bedeutung und kein Formelzeichen
sdd_const_faktor: float = 611.2
sdd_const_exponent_zaehler: float = 17.62
sdd_const_exponent_nenner: float = 243.12
sdd_const_kelvin_korrektur_term: float = 273.15
# 7. Spezifische Gaskonstante trockener Luft (R_st in J/(kg * K))
R_st: float = 287.05
# 8. Spezifische Gaskonstante von Wasserdampf (R_sD in J/(kg * K))
R_sD: float = 461.5

# - Fortlaufend berechnete Werte -
# 1. Temperatur in Abhaengigkeit von der Hoehe des Flugzeugs (T(y) in K)
T: float
# 2. Saettigungsdampfdruck in Abhaengigkeit von der Temperatur (p_s(T) in Pa)
p_s: float
# 3. Tatsaechlicher Dampfdruck in Abhaengigkeit von der Temperatur (p_v(T) in Pa)
p_v: float
# 4. Luftdruck in Abhaengigkeit von der Hoehe des Flugzeugs (p(y) in Pa)
p: float
# 5. Spezifische Gaskonstante in Abhaengigkeit vom Luftdruck (R_sf(p) in J/(kg * K))
R_sf: float
# 6. Die Luftdichte (rho in kg/m^3)
#   - In Abhaengigkeit von: Luftdruck, spezifische Gaskonstante, Temperatur
rho: float


# - Die festen Konstanten werden als globale "final" oder "const" (gibt es so was in Python) globale Variablen gesetzt -
# - Alle anderen Variablen werden als globale Variablen deklariert, aber ihnen wird noch kein Wert zugewiesen -

# - TODO: Werden Getter-Methoden benoetigt? Falls ja hier einfuegen (z.B. Luftdichte)-

# - Setzt die vom Nutzer festgelegten Konstanten -
def set_user_constants(user_y_max: float, user_y_min: float, user_t_max, user_t_min, user_varphi):
    # 0. globale Variablen deklarieren
    global y_max
    global y_min
    global t_max
    global t_min
    global varphi

    # 1. die vom Nutzer festgelegten Konstanten setzen
    y_max = user_y_max
    y_min = user_y_min
    t_max = user_t_max
    t_min = user_t_min
    varphi = user_varphi

    # 2. die abgeleiteten Konstanten setzen (set_derived_constants())
    return

# - Setzt die vom abgeleiteten Konstanten -
def set_derived_constants():
    # - rough outline of how this method would look like -
    # 1. die vom abgeleiteten Konstanten setzen
    _set_temperatur_aenderungsrate()

    return

def _set_temperatur_aenderungsrate():
    # 0. globale Variablen deklarieren
    global a

    global t_max
    global t_min
    global y_max
    global y_min

    # 1. Formel der Temperaturaenderungsrate
    a = (t_max - t_min)/(y_max - y_min)
    return

def _set_bezugs_luftdruck():
    # 0. globale Variablen deklarieren
    global p0
    global p_Meer
    global a_standard
    global t_min
    global y_min
    global M
    global g
    global R

    # 1. Formel des Bezugsluftdrucks
    p0 = p_Meer * math.pow(1 - (a_standard * y_min) / (t_min + a_standard * y_min), (M * g)/(R * a_standard))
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