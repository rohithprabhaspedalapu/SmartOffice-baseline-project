import numpy as np
from env import SmartOfficeEnergyEnv

env = SmartOfficeEnergyEnv(task="medium")
obs = env.reset()

scores = []
for _ in range(50):
    action = {
        "set_temperature": 22.0,
        "set_lighting": 0.7,
        "toggle_appliance": False
    }
    obs, reward, done = env.step(action)
    scores.append(reward)

print("Baseline average score:", np.mean(scores))
