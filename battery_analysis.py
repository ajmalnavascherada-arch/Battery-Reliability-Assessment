import pandas as pd

battery = pd.read_csv("data/battery_data.csv")

print(battery.head())
print("\n")
print(battery.describe())
initial_capacity = battery["Capacity_Ah"].iloc[0]

battery["SOH"] = (
    battery["Capacity_Ah"] / initial_capacity
) * 100
print(
    battery[["Cycle", "Capacity_Ah", "SOH"]].head()
)
import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))

plt.plot(
    battery["Cycle"],
    battery["Capacity_Ah"]
)

plt.xlabel("Cycle Number")
plt.ylabel("Capacity (Ah)")
plt.title("Battery Capacity Fade")
plt.grid()

plt.savefig("figures/capacity_fade.png")

plt.show()
plt.figure(figsize=(8,5))

plt.plot(
    battery["Cycle"],
    battery["SOH"]
)

plt.xlabel("Cycle Number")
plt.ylabel("SOH (%)")
plt.title("State of Health Evolution")
plt.grid()

plt.savefig("figures/soh_curve.png")

plt.show()
plt.figure(figsize=(8,5))

plt.plot(
    battery["Cycle"],
    battery["Resistance_Ohm"]
)

plt.xlabel("Cycle Number")
plt.ylabel("Resistance (Ohm)")
plt.title("Internal Resistance Growth")
plt.grid()

plt.savefig("figures/resistance_growth.png")

plt.show()
eol = battery[battery["SOH"] < 80]

if not eol.empty:
    print(
        "Battery End of Life Cycle:",
        int(eol.iloc[0]["Cycle"])
    )
else:
    print(
        "Battery has not reached EOL"
    )
print(
    battery[
        [
            "Capacity_Ah",
            "Temperature_C",
            "Resistance_Ohm",
            "Voltage_V"
        ]
    ].corr()
)
battery.to_csv(
    "battery_analysis.csv",
    index=False
)
