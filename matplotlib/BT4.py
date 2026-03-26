import matplotlib.pyplot as plt
import numpy as np

diem_thi = [4.5, 6.0, 7.2, 8.5, 5.5, 6.8, 7.0, 9.0, 8.2, 6.1,
            5.9, 7.4, 8.0, 6.5, 7.8, 5.2, 6.9, 7.1, 8.7, 9.2]

plt.figure(figsize=(8, 5))

plt.hist(
    diem_thi,
    bins=5,
    color="orange",
    edgecolor="black"
)

plt.title("Histogram phân bố điểm thi")
plt.xlabel("Điểm")
plt.ylabel("Số sinh viên")

plt.grid(axis="y", linestyle="--", linewidth=0.5)

plt.show()
