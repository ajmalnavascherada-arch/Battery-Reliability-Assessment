import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

battery = pd.read_csv("battery_analysis.csv")

X = battery[["Cycle"]]
y = battery["SOH"]

model = LinearRegression()
model.fit(X, y)

future_cycles = pd.DataFrame({
    "Cycle": np.arange(1,1501)
})

predicted_soh = model.predict(future_cycles)

for cycle, soh in zip(
    future_cycles["Cycle"],
    predicted_soh
):
    if soh <= 80:
        eol_cycle = cycle
        break

print("Predicted EOL Cycle:", eol_cycle)
print("Intercept:", model.intercept_)
print("Slope:", model.coef_[0])
actual_eol = 647
predicted_eol = 665

error = abs(predicted_eol - actual_eol)

error_percent = (
    error / actual_eol
) * 100

print(f"Prediction Error: {error:.2f} cycles")
print(f"Prediction Error (%): {error_percent:.2f}%")
from sklearn.metrics import r2_score

predictions = model.predict(X)

r2 = r2_score(y, predictions)

print("R² Score:", r2)
import matplotlib.pyplot as plt

plt.figure(figsize=(10,6))

plt.scatter(
    battery["Cycle"],
    battery["SOH"],
    s=10,
    alpha=0.5,
    label="Actual SOH"
)

plt.plot(
    battery["Cycle"],
    model.predict(X),
    linewidth=3,
    label="Predicted SOH"
)

plt.axhline(
    y=80,
    linestyle="--",
    label="EOL Threshold"
)

plt.xlabel("Cycle Number")
plt.ylabel("SOH (%)")
plt.title("Battery SOH Prediction")

plt.legend()
plt.grid()
plt.savefig("figures/soh_prediction.png")
plt.show()