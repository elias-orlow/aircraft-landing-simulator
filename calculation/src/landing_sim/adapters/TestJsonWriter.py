from landing_sim.adapters.json_writer import (
    OUTPUT_PATH,
    FlightData,
    results_to_dict,
    write_to_file,
)


class DummyCalculations:

    # random values for json_writer to read and make a json file out of
    def get_values(self) -> FlightData:
        return FlightData(
            id=1,
            time=0,
            X=300,
            Y=300,
            pitch=5,
            X_force=50,
            Y_force=50,
            X_speed=200,
            Y_speed=20,
            X_acceleration=30,
            Y_acceleration=10,
            roll_friction=0,
        )


# calling the json_writer class and its methods to actually create a json file
if __name__ == "__main__":
    results = DummyCalculations().get_values()
    path = OUTPUT_PATH.with_name("dummyFlightData.json")
    write_to_file(results_to_dict(results), path)
    print(f"Gespeichert unter: {path}")