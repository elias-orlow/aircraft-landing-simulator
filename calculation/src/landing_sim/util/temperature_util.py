# --- This module provides helper methods for the calculation of the temperature ---

# Globale Variablen
kelvin_korrektur_term: float = 273.15


def celsius_to_kelvin(temp_in_celsius: float) -> float:
    return temp_in_celsius + kelvin_korrektur_term

def kelvin_to_celsius(temp_in_kelvin: float) -> float:
    return temp_in_kelvin - kelvin_korrektur_term