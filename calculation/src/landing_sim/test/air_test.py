from physics import air
from util import temperature_util as tu
import time

def test_air():
    # Startvariablen
    starthoehe_flugzeug: float = 1000
    hoehe_landebahn: float = 100
    temperatur_starthoehe: float = tu.celsius_to_kelvin(-50)
    temperatur_landebahn: float = tu.celsius_to_kelvin(20)
    luftfeuchtigkeit: float = 0.75

    # Startvariablen setzen
    air.set_constants(starthoehe_flugzeug, hoehe_landebahn,
                      temperatur_starthoehe, temperatur_landebahn, luftfeuchtigkeit)


    hoehe_flugzeug = starthoehe_flugzeug
    step: int = 1
    while True:

        air.update_continuous_variables(hoehe_flugzeug)
        print_current_state(step, hoehe_flugzeug, (hoehe_flugzeug - hoehe_landebahn))

        if hoehe_flugzeug <= hoehe_landebahn:
            return

        hoehe_flugzeug = hoehe_flugzeug - 0.1 * (starthoehe_flugzeug - hoehe_landebahn)

        step = step + 1
        time.sleep(2)
    return

def print_current_state(step: int, hoehe_flugzeug: float, differenz: float):
    temperatur = tu.kelvin_to_celsius(air.get_temperatur())
    saettigungsdampfdruck = air.get_saettigungsdampfdruck()
    tatsaechlicher_dampfdruck = air.get_tatsaechlicher_dampfdruck()
    luftdruck = air.get_luftdruck()
    spezifische_gaskonstante = air.get_spezifische_gaskonstante()
    luftdichte = air.get_luftdichte()

    print("STEP: ", step)
    print()
    print("Hoehe des Flugzeugs: ", hoehe_flugzeug)
    print("Hoehe ueber der Landebahn: ", differenz)
    print("Temperatur: ", temperatur)
    print("Saettigungsdampfdruck: ", saettigungsdampfdruck)
    print("Tatsaechlicher Dampfdruck: ", tatsaechlicher_dampfdruck)
    print("Luftdruck: ", luftdruck)
    print("Spezifische Gaskonstante: ", spezifische_gaskonstante)
    print("Luftdichte: ", luftdichte)
    print("--------------------------------------")
    return