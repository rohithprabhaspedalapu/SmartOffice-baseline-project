# SmartOfficeEnergyEnv

## Description
A real-world OpenEnv environment simulating smart energy management in office buildings. The agent balances comfort and energy efficiency.

## Action Space
- `set_temperature: float` (°C)
- `set_lighting: float` (0.0–1.0)
- `toggle_appliance: bool`

## Observation Space
- `temperature: float`
- `humidity: float`
- `occupancy: int`
- `light_level: float`
- `energy_usage: float`

## Tasks
- **Easy:** Single room comfort.
- **Medium:** Multiple rooms, varying occupancy.
- **Hard:** Whole building optimization.

## Reward Function
Partial progress signals:
- Comfort closeness to 22°C.
- Energy efficiency.
- Sustainability (lighting balance).

## Setup
```bash
docker build -t smartoffice .
docker run smartoffice
