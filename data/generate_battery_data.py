import numpy as np
import pandas as pd

np.random.seed(42)

cycles = np.arange(1, 1001)

capacity = 2.0 - 0.0006 * cycles + np.random.normal(0, 0.005, len(cycles))

temperature = 25 + 0.01 * cycles + np.random.normal(0, 0.5, len(cycles))

resistance = 0.05 + 0.00008 * cycles + np.random.normal(0, 0.001, len(cycles))

voltage = 4.2 - 0.0002 * cycles + np.random.normal(0, 0.01, len(cycles))

battery = pd.DataFrame({
    "Cycle": cycles,
    "Capacity_Ah": capacity,
    "Temperature_C": temperature,
    "Resistance_Ohm": resistance,
    "Voltage_V": voltage
})

battery.to_csv("battery_data.csv", index=False)

print("Dataset created")