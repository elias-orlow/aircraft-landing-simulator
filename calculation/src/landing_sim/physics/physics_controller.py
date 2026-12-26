# --- this module is the controller of the physics modules ---
def set_physical_constants(constants_dict: dict):
    return


def run_physics_calculations(z):
    ## UPDATE STATE ON EVERY MODULE IN CORRECT ORDER
    
    ## CHECK FOR STATE CHANGE AND PREPARE FUNCTION F
    
    ## CALL EULER STEP WITH PREPARED F
    new_z = ...
    ## RETURN TUPLE OF NEW Z AND PHASE (GETS SAVED IN SIMULATION RUNNER)
    
    ## PHASE RETURN IS GOOD -> SIMULATION CAN STOP IF PHASE = FINISHED
    
    return new_z