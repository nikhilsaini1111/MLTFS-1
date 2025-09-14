import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

avg = float(input("Enter average value: "))
coef = float(input("Enter MA coefficient: "))
periods = 12

np.random.seed(10)
noise = np.random.normal(0, 1, periods + 1)

values = []
for i in range(1, periods + 1):
    y = avg + coef * noise[i - 1] + noise[i]
    values.append(y)

time = np.arange(1, periods + 1)
data = pd.DataFrame({
    "Time": time,
    "Noise_t": noise[1:periods + 1],
    "Noise_t-1": noise[0:periods],
    "Output": values
})

print("\n--- Output Table (MA(1)) ---")
print(data)

plt.figure(figsize=(10, 5))
plt.plot(time, values, marker='s', label="Output (MA(1))")
plt.axhline(avg, color='green', linestyle='--', label=f"Average={avg}")
plt.xlabel("Time")
plt.ylabel("Output")
plt.title("MA(1) Process Simulation")
plt.legend()
plt.show()
