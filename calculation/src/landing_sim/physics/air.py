import math

# --- Dieses Modul ist zustaendig fuer die Berechnung von allem,
#     was mit der Zusammensetzung und Temperatur der Luft zu tun hat. ---

# - Hilfsvariablen -
DEFAULT_FLOAT_VALUE: float = -1.0


# - Vom Nutzer festgelegte Konstanten -
# 1. Starthoehe des Flugzeugs (y_max in m)
y_max: float= DEFAULT_FLOAT_VALUE
# 2. Hoehe der Landebahn (y_min in m)
y_min: float= DEFAULT_FLOAT_VALUE
# 3. Temperatur auf Starthoehe des Flugzeugs (t_max in K)
t_max: float= DEFAULT_FLOAT_VALUE
# 4. Temperatur auf Hoehe der Landebahn (t_min in K)
t_min: float= DEFAULT_FLOAT_VALUE
# 5. Relative Luftfeuchigkeit (varphi von 0.0 bis 1.0)
varphi: float = DEFAULT_FLOAT_VALUE


# - Daraus abgeleitete Konstanten -
# 1. Temperaturaenderungsrate (a in K/m)
a: float= DEFAULT_FLOAT_VALUE
# 2. Bezugsluftdruck (p0 in Pa)
p0: float= DEFAULT_FLOAT_VALUE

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
T: float= DEFAULT_FLOAT_VALUE
# 2. Saettigungsdampfdruck in Abhaengigkeit von der Temperatur (p_s(T) in Pa)
p_s: float= DEFAULT_FLOAT_VALUE
# 3. Tatsaechlicher Dampfdruck in Abhaengigkeit von der Temperatur (p_v(T) in Pa)
p_v: float= DEFAULT_FLOAT_VALUE
# 4. Luftdruck in Abhaengigkeit von der Hoehe des Flugzeugs (p(y) in Pa)
p: float= DEFAULT_FLOAT_VALUE
# 5. Spezifische Gaskonstante in Abhaengigkeit vom Luftdruck (R_sf(p) in J/(kg * K))
R_sf: float= DEFAULT_FLOAT_VALUE
# 6. Die Luftdichte (rho in kg/m^3)
#   - In Abhaengigkeit von: Luftdruck, spezifische Gaskonstante, Temperatur
rho: float= DEFAULT_FLOAT_VALUE


# - Die festen Konstanten werden als globale "final" oder "const" (gibt es so was in Python) globale Variablen gesetzt -
# - Alle anderen Variablen werden als globale Variablen deklariert, aber ihnen wird noch kein Wert zugewiesen -

# - Getter Methoden -
def get_temperatur() -> float:
    return T

def get_saettigungsdampfdruck() -> float:
    return p_s

def get_tatsaechlicher_dampfdruck() -> float:
    return p_v

def get_luftdruck() -> float:
    return p

def get_spezifische_gaskonstante() -> float:
    return R_sf

def get_luftdichte() -> float:
    return rho



# - Setzt die einstellbaren Konstanten des Programms -
def set_constants(user_y_max: float, user_y_min: float, user_t_max, user_t_min, user_varphi):
    # 1. die vom Nutzer festgelegten Konstanten setzen
    _set_user_constants(user_y_max, user_y_min, user_t_max, user_t_min, user_varphi)

    # 2. die abgeleiteten Konstanten setzen
    _set_derived_constants()
    return

# - Setzt die vom Nutzer festgelegten Konstanten -
def _set_user_constants(user_y_max: float, user_y_min: float, user_t_max, user_t_min, user_varphi):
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
    return

# - Setzt die vom abgeleiteten Konstanten -
def _set_derived_constants():
    # - rough outline of how this method would look like -
    # 1. die vom abgeleiteten Konstanten setzen
    _set_temperatur_aenderungsrate()
    _set_bezugs_luftdruck()
    return

def _set_temperatur_aenderungsrate():
    # 0. globale Variablen deklarieren
    global a

    # 1. Formel der Temperaturaenderungsrate
    a = (t_max - t_min)/(y_max - y_min)
    return

def _set_bezugs_luftdruck():
    # 0. globale Variablen deklarieren
    global p0

    # 1. Formel des Bezugsluftdrucks
    basis: float = 1 - (a_standard * y_min) / (t_min + a_standard * y_min)
    exponent: float = (M * g) / (R * a_standard)
    p0 = p_Meer * float(basis ** exponent) # type: ignore (sonst kriegt man eine warnung)
    return

# - Aktualisiert die fortlaufenden Groessen -
# y ist die aktuelle Hoehe des Flugzeugs
def update_continuous_variables(y: float):
    # - rough outline of how this method would look like -
    # 1. Temperatur aktualisieren
    _update_temperatur(y)
    # 2. Saettigungsdampfdruck aktualisieren
    _update_saettigungsdampfdruck()
    # 3. Tatsaechlicher Dampfdruck aktualisieren
    _update_tatsaechlicher_dampfdruck()
    # 4. Lufdtruck aktualisieren
    _update_luftdruck(y)
    # 5. Spezifische Gaskonstante aktualisieren
    _update_spezifische_gaskonstante()
    # 6. Luftdichte aktualisieren
    _update_luftdichte()
    return

# y ist die aktuelle Hoehe des Flugzeugs
def _update_temperatur(y: float):
    # 0. globale Variablen deklarieren
    global T

    # 1. Formel der Temperatur
    T = a * (y - y_min) + t_min
    return

def _update_saettigungsdampfdruck():
    # 0. globale Variablen deklarieren
    global p_s

    # 1. Formel des Saettigungsdampfdrucks
    zaehler: float = sdd_const_exponent_zaehler * (T - sdd_const_kelvin_korrektur_term)
    nenner: float = sdd_const_exponent_nenner + (T - sdd_const_kelvin_korrektur_term)
    p_s = sdd_const_faktor * math.exp(zaehler / nenner) # type: ignore (sonst kriegt man eine warnung)
    return

def _update_tatsaechlicher_dampfdruck():
    # 0. globale Variablen deklarieren
    global p_v

    # 1. Formel des tatsaechlichen Dampfdrucks
    p_v = varphi * p_s
    return

# y ist die aktuelle Hoehe des Flugzeugs
def _update_luftdruck(y: float):
    # 0. globale Variablen deklarieren
    global p

    # 1. Formel des Luftdrucks
    # - Wenn a == 0 dann kann man die andere Formel nicht benutzen,
    # da wir sonst durch 0 teilen.
    # Deswegen muss die klassische barometrische Hoehenformel benutzt werden. -
    if a == 0:
       p = p0 * math.exp(-(M * g * (y - y_min))/(R * t_min)) # type: ignore (sonst kriegt man eine warnung)
    else:
        p = p0 * (1 - (abs(a)*(y - y_min)) / t_min) ** ((M * g) / (R * abs(a)))
    return

def _update_spezifische_gaskonstante():
    # 0. globale Variablen deklarieren
    global R_sf

    # 1. Formel der spezifischen Gaskonstante
    R_sf = R_st / (1 - (p_v/p) * (1 - (R_st/R_sD)))
    return

def _update_luftdichte():
    # 0. globale Variablen deklarieren
    global rho

    # 1. Formel der Luftdichte
    rho = p / (R_sf * T)
    return

# TODO: Fragen ob okay. Die Methode hier kann verwendet werden, um bei tests die luftdichte konstant zu lassen
def _override_luftdichte(new_rho):
    global rho
    rho = new_rho