def easy_grader(state):
    return max(0.0, 1.0 - abs(state["temperature"] - 22.0) / 10.0)

def medium_grader(state):
    comfort = max(0.0, 1.0 - abs(state["temperature"] - 22.0) / 10.0)
    efficiency = max(0.0, 1.0 - state["energy_usage"] / 100.0)
    return 0.7 * comfort + 0.3 * efficiency

def hard_grader(state):
    comfort = max(0.0, 1.0 - abs(state["temperature"] - 22.0) / 10.0)
    efficiency = max(0.0, 1.0 - state["energy_usage"] / 100.0)
    sustainability = max(0.0, 1.0 - abs(state["light_level"] - 0.7))
    return 0.5 * comfort + 0.3 * efficiency + 0.2 * sustainability
