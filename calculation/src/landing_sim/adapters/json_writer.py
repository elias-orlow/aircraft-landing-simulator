import json
from dataclasses import dataclass, asdict, fields
from pathlib import Path
from typing import Any
from landing_sim.adapters.json_reader import _require_int


# Writes the "content" to the file located at the "filepath"
# if "append" is true, the file is appended, otherwise it is overwritten
# TODO: content as list of dictionaries?

# where the json file is saved and its name
OUTPUT_PATH = Path(__file__).resolve().parents[2] / "examples" / "flightData.json"


# which keys are expected to get written into a json file
EXPECTED_KEYS = (
    "id",
    "time",
    "X",
    "Y",
    "pitch",
    "X force",
    "Y force",
    "X speed",
    "Y speed",
    "X acceleration",
    "Y acceleration",
    "roll friction",
)


# defining the datatype for each key
@dataclass
class FlightData:
    id: int
    time: int
    X: float
    Y: float
    pitch: float
    X_force: float
    Y_force: float
    X_speed: float
    Y_speed: float
    X_acceleration: float
    Y_acceleration: float
    roll_friction: float

    # checks if each key is present in the FlightData class and if its datatype is correct
    def __post_init__(self):
        for field in fields(self):
            check = _require_int if field.type is int else _require_float
            setattr(self, field.name, check(vars(self), field.name))


# exception for when an entry is not a float
def _require_float(entry: dict, key: str) -> float:
      value = entry[key]
      if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(
                  f"Feld '{key}' muss numerisch sein, erhalten: {type(value).__name__} ({value!r})"
            )
      return float(value)



# extracting the results from our python equations that are important for the simulation aka. that have to be sent over to unity
def get_calc_results () -> FlightData:
      # TODO: adding the exact method names and their classes that calculate each value
      # CURRENT PROBLEM: I don't know the exact methods and their classes for each calculated result. This can only be done
      # if every variable, that has to be calculated, is calculate-able

      #EXAMPLE, if the X and Y coordinates are calculated in the Class "PositionClass" with the methods "calculateX" and "calculateY":
      # X = PositionClass().calculateX()
      # Y = PositionClass().calculateY()
      # return X, Y
      raise NotImplementedError("calculation classes are not ready yet")


# writing the extracted results from get_calc_results into a dictionary "flightDataDict"
def results_to_dict (results: FlightData) -> dict:
      # TODO: assigning each variable from get_calc_results to the fitting key in the dict
      # CURRENT PROBLEM: same as before, I need to know every class and method for each result that has to be sent to unity
      #EXAMPLE:
      # "X" -> "X"   ---> the X Position has to be assigned to the key "X" in the dictionary
      # "Y" -> "Y"   ---> the Y Position has to be assigned to the key "Y" in the dictionary
    return {key.replace("_", " "): value for key, value in asdict(results).items()}


# reading flightDataDict and writing a json file out of these parameters
def write_to_file(data: dict, filepath: Path = OUTPUT_PATH, append: bool = False) -> None:

    filepath.parent.mkdir(parents=True, exist_ok=True)
    document = {"status": "FLIGHTDATA", "flight data": []}
    if append and filepath.exists():
        document = json.loads(filepath.read_text(encoding="utf-8"))
    document["flight data"].append(data)
    filepath.write_text(json.dumps(document, indent=2), encoding="utf-8")



##### TESTING FOR JSON_READER ##########


#testing retrieval of parameters of json_reader from a different class
#from pathlib import Path
#from landing_sim.adapters.json_reader import parse_json, read_json
#
#pfad = Path(__file__).resolve().parents[2] / "examples" / "userDataExample.json"
#userData = parse_json(read_json(str(pfad)))
#
#print(userData.plane_x, userData.plane_y)