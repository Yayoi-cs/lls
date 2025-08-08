import os
import sys
import csv
import numpy as np
import matplotlib.pyplot as plt

if len(sys.argv) != 3:
    print("Usage: python3 s.py <csv> <degree>")
    sys.exit(1)

filePath = sys.argv[1]
if not os.path.isfile(filePath):
    print(f"{sys.argv[1]} not found")
    sys.exit(1)

degree = int(sys.argv[2])

x_data = []
y_data = []

with open(filePath) as fd:
    r = csv.reader(fd)
    l = [row for row in r]

for rr in l:
    x = float(rr[0].strip())
    y = float(rr[1].strip())
    x_data.append(x)
    y_data.append(y)

x_data = np.array(x_data)
y_data = np.array(y_data)

if len(x_data) <= degree:
    print(f"Error: Need at least {degree + 1} data points")
    sys.exit(1)

plt.figure(figsize=(10, 6))
plt.scatter(x_data, y_data, color='blue', s=50, alpha=0.7, zorder=5)

x_min = min(x_data)
x_max = max(x_data)
x_vals = np.linspace(x_min, x_max, 200)

coeffs = np.polyfit(x_data, y_data, degree)

y_vals = np.polyval(coeffs, x_vals)

equation = f"y = "
for j, coeff in enumerate(coeffs):
    power = degree - j
    if j == 0:
        if power == 1:
            equation += f"{coeff:.4f}x"
        elif power == 0:
            equation += f"{coeff:.4f}"
        else:
            equation += f"{coeff:.4f}x^{power}"
    else:
        if coeff >= 0:
            sign = " + "
        else:
            sign = " - "
            coeff = abs(coeff)
        
        if power == 1:
            equation += f"{sign}{coeff:.4f}x"
        elif power == 0:
            equation += f"{sign}{coeff:.4f}"
        else:
            equation += f"{sign}{coeff:.4f}x^{power}"

print(equation)

for j, coeff in enumerate(coeffs):
    power = degree - j
    print(f"  a_{power} = {coeff:.6f}")

y_pred = np.polyval(coeffs, x_data)
ss_res = np.sum((y_data - y_pred) ** 2)
ss_tot = np.sum((y_data - np.mean(y_data)) ** 2)
r_squared = 1 - (ss_res / ss_tot)
print(f"  R**2 = {r_squared:.6f}")

rmse = np.sqrt(np.mean((y_data - y_pred) ** 2))
print(f"  RMSE = {rmse:.6f}")

plt.plot(x_vals, y_vals, color='red', linewidth=2)

plt.xlabel('X')
plt.ylabel('Y')
plt.title('hoge')
plt.legend()
plt.grid(True)
plt.show()
