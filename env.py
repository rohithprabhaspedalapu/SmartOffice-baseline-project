import random
from models import Observation, Action

class SmartOfficeEnergyEnv:
    def __init__(self, task="easy"):
        self.task = task
        self.reset()

    def reset(self):
        self.temperature = 22.0
        self.humidity = 50.0
        self.occupancy = 5 if self.task == "easy" else random.randint(0, 50)
        self.light_level = 0.5
        self.energy_usage = 0.0
        return self.state()

    def state(self) -> Observation:
        return {
            "temperature": self.temperature,
            "humidity": self.humidity,
            "occupancy": self.occupancy,
            "light_level": self.light_level,
            "energy_usage": self.energy_usage,
        }

    def step(self, action: Action):
        # Apply action
        self.temperature = action["set_temperature"]
        self.light_level = action["set_lighting"]
        if action["toggle_appliance"]:
            self.energy_usage += 1.0

        # Reward shaping
        comfort = 1.0 - abs(self.temperature - 22.0) / 10.0
        comfort = max(0.0, comfort)
        efficiency = max(0.0, 1.0 - self.energy_usage / 100.0)

        if self.task == "easy":
            reward = comfort
        elif self.task == "medium":
            reward = 0.7 * comfort + 0.3 * efficiency
        else:  # hard
            reward = 0.5 * comfort + 0.3 * efficiency + 0.2 * (1.0 - abs(self.light_level - 0.7))

        done = False
        return self.state(), reward, done
