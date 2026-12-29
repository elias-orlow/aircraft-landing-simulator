# reading user defined parameters from a json file sent by unity
# in order to calculate the flight trajectory
# 1. retrieve the json file from the unity client
# 2. parse specific parameters out of the json file into useable types (int, str)
# 3. assign each parameter to a fitting keyword (x-position = plane_x)

import json
from pathlib import Path
from dataclasses import dataclass

# reading the sent json file and creating a dictionary from said json
def read_json(filepath: str):
    userDataJson = open(filepath).read()  # opening and reading the json file at filepath
    userDataDict = json.loads(userDataJson)  # creating a dictionary out of the json file
    return userDataDict


# defining the required types for each key in json
@dataclass
class UserData:
    plane_x: int
    plane_y: int
    velocity: int
    sink_rate: int
    pitch: int
    thrust_factor: int
    horizontal_wind: int
    vertical_wind: int
    temperature: int
    length_of_runway: int
    brake_factor: int
    material_of_runway: str
    wetness: str
    aircraft_type: str

#exception for when an entry is not an integer
def _require_int(entry: dict, key: str) -> int:
    value = entry[key]
    if type(value) is not int:  # excludes bool, float, str and None
        raise TypeError(
            f"Feld '{key}' muss int sein, erhalten: {type(value).__name__} ({value!r})"
        )
    return value

#exception for when an entry is not a string
def _require_str(entry: dict, key: str) -> str:
    value = entry[key]
    if type(value) is not str:
        raise TypeError(
            f"Feld '{key}' muss str sein, erhalten: {type(value).__name__} ({value!r})"
        )
    return value

# iterating through userDataDict to parse the parameters for future calculations
def parse_json(userData_dict: dict) -> UserData:
    userdata = userData_dict.get("userdata")
    if not isinstance(userdata, list) or not userdata:
        raise ValueError("Feld 'userdata' muss eine nicht-leere Liste sein.")

    entry = userdata[0]
    if not isinstance(entry, dict):
        raise TypeError(f"userdata[0] muss ein dict sein, erhalten: {type(entry).__name__}")

    #for easier access of parameters from different classes
    #to access (for example) the plane_x parameter, write 'userData: UserData' in the class and then access it via 'self.userData.plane_x'
    #example:
    #def abc (self, userData: UserData)
    #   x = userData.plane_x
    #   y = userData.plane_y
    return UserData(
        plane_x=_require_int(entry, "plane X"),
        plane_y=_require_int(entry, "plane Y"),
        velocity=_require_int(entry, "velocity"),
        sink_rate=_require_int(entry, "sink rate"),
        pitch=_require_int(entry, "pitch"),
        thrust_factor=_require_int(entry, "thrust factor"),
        horizontal_wind=_require_int(entry, "horizontal wind"),
        vertical_wind=_require_int(entry, "vertical wind"),
        temperature=_require_int(entry, "temperature"),
        length_of_runway=_require_int(entry, "length of runway"),
        brake_factor=_require_int(entry, "brake factor"),
        material_of_runway=_require_str(entry, "material of runway"),
        wetness=_require_str(entry, "wetness"),
        aircraft_type=_require_str(entry, "aircraft type"),
    )




########## TESTS ###############


#testing read_json()
#if __name__ == "__main__":
#    base_dir = Path(__file__).resolve().parent
#    filepath = base_dir.parents[1] / "examples" / "userDataExample.json"
#    result = read_json(str(filepath))
#    print(result)



#testing parse_json()
#if __name__ == "__main__":
#    base_dir = Path(__file__).resolve().parent
#    filepath = base_dir.parents[1] / "examples" / "userDataExample.json"
#
#    raw = read_json(str(filepath))
#    parsed = parse_json(raw)
#
#    values = parsed.values() if isinstance(parsed, dict) else vars(parsed).values()
#
#    for value in values:
#        if type(value) is int:
#            print("int:", value)
#
#    for value in values:
#        if type(value) is str:
#            print("str:", value)