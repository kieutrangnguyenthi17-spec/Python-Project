import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 200)
y = np.linspace(-5, 5, 200)
X, Y = np.meshgrid(x, y)

Z = np.sqrt(1 + 0.3*X**2 + 0.3*Y**2)

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection="3d")

surf1 = ax.plot_surface(X, Y, Z, cmap="jet", vmin=-5, vmax=5)
surf2 = ax.plot_surface(X, Y, -Z, cmap="jet", vmin=-5, vmax=5)

ax.set_title("Hyperboloid")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")

fig.colorbar(surf1, ax=ax, shrink=0.7)

plt.show()
