import os
import sys
import csv
import numpy
from numpy.linalg import inv
import matplotlib.pyplot as plt

filePath = "example5.csv"
if not os.path.isfile(filePath):
    print(f"{sys.argv[1]} not found")
    exit(1)

x_data = []
y_data = []

with open(filePath) as fd:
    r = csv.reader(fd)
    l = [row for row in r]

xa2 = 0
xa = 0
one = 0
xaya = 0
ya = 0
for rr in l:
    x = float(rr[0].strip())
    y = float(rr[1].strip())
    x_data.append(x)
    y_data.append(y)
    one += 1
    xa2 += x**2
    xa += x
    xaya += x*y
    ya += y

a_mat = numpy.array([[xa2,xa],[xa,one]])
ainv = inv(a_mat)

b_mat = numpy.array([[xaya],[ya]])
res = numpy.dot(ainv,b_mat)

a = res[0][0]
b = res[1][0]

print(f"{a=}")
print(f"{b=}")

rmse = 0
for i in range(len(y_data)):
    eq = a*x_data[i]+b
    rmse += (eq-y_data[i])**2

rmse = numpy.sqrt(rmse/len(y_data))
print(f"{rmse=}")


y2050 = a*2050+b
print(f"predict 2050 y:{y2050}")
x9 = (9.00-b)/a
print(f"predict x value when y == 9.00:  {x9}")

plt.scatter(x_data, y_data, color='blue')

x_min = min(x_data)
x_max = max(x_data)
x_vals = numpy.linspace(x_min, x_max, 100)
y_vals = a * x_vals + b
plt.plot(x_vals, y_vals, color='red', label=f'y = {a:.2f}x + {b:.2f}')

plt.xlabel('X')
plt.ylabel('Y')
plt.title(filePath)
plt.legend()
plt.grid(True)
plt.show()
