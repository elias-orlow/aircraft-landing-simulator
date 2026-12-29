# Jasmin
import json

from landing_sim.adapters.json_reader import UserData


# Writes the "content" to the file located at the "filepath"
# if "append" is true, the file is appended, otherwise it is overwritten
# TODO: content as list of dictionaries?


# reading flightDataDict and writing a json file out of these parameters
def write_to_file(filepath: str, flightDataDict, append: bool):
    flightDataJson = json.dumps(flightDataDict)
    return


# copied from flightDataExample.json
flightDataDict = {
      "id": 1,
      "time": 0,
      "X": 300,
      "Y": 300,
      "pitch": 5,
      "X force": 50,
      "Y force": 50,
      "X speed": 200,
      "Y speed": 20,
      "X acceleration": 30,
      "Y acceleration": 10,
      "roll friction": 0
}

#testing retrieval of parameters of json_reader from a different class
#from pathlib import Path
#from landing_sim.adapters.json_reader import parse_json, read_json
#
#pfad = Path(__file__).resolve().parents[2] / "examples" / "userDataExample.json"
#userData = parse_json(read_json(str(pfad)))
#
#print(userData.plane_x, userData.plane_y)