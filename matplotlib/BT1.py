import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-6, 6, 400)

y = 3*x**5 + 20*x**4 - 10*x**3 - 240*x**2 - 250*x + 200

plt.figure(figsize=(8, 5))

plt.plot(
    x,
    y,
    color='red',
    linestyle='-.',
    linewidth=3
)

plt.title("Fifth Degree Polynomial")
plt.xlabel("x")
plt.ylabel("y")

plt.xlim(-6, 6)
plt.ylim(-1000, 400)

plt.grid(True)

plt.show()
