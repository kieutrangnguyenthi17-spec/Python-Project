import numpy as np
import matplotlib.pyplot as plt

x_left = np.linspace(-3*np.pi, 0, 400)
y_left = 1.5*np.sin(x_left)

x_right = np.linspace(0, 3*np.pi, 400)
y_right = 1.5*np.sin(x_right)

theta = np.linspace(0, 2*np.pi, 3000)
r = 2 + np.cos(10*theta) + 2*np.sin(5*theta)
x_flower = r * np.cos(theta)
y_flower = r * np.sin(theta)

plt.figure(figsize=(8, 5))

plt.plot(
    x_left, y_left,
    color="red", linestyle=":", linewidth=2,
    label=r"y = 1.5sin(x) with x in [-3pi; 0]"
)

plt.plot(
    x_flower, y_flower,
    color="green", linestyle="-", linewidth=2,
    label=r"r = 2 + cos(10*theta) + 2sin(5*theta)"
)

plt.plot(
    x_right, y_right,
    color="blue", linestyle=":", linewidth=2,
    label=r"y = 1.5sin(x) with x in [0; 3pi]"
)

plt.xlim(-10, 10)
plt.ylim(-6.5, 6.5)

plt.grid(True)

ax = plt.gca()
ax.set_aspect("equal", adjustable="box")

plt.legend(loc="upper center")
plt.show()
