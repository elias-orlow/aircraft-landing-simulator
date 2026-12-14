# reading user defined parameters from a json file sent by unity
# in order to calculate the flight trajectory
# 1. retrieve the json file from the unity client
# 2. parse the json file and extract the parameters
# 3. send said parameters to the necessary calculation methods
#TODO: doesnt work yet
import json

# reading the sent json file and creating a dictionary from said json
def read_json(filepath: str):
    userDataJson = open().read()  # opening and reading the json file at filepath
    userDataDict = json.loads(userDataJson)  # creating a dictionary out of the json file
    return

# iterating through userDataDict to parse the parameters for future calculations
def parse_json(userDataDict):
    for i in userDataDict:
        print (i)
        for k in userDataDict[i]:
            print (k) , userDataDict[i][k]
    return


# sending the parsed parameters to different classes
def send_parameters():
    return




