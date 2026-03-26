import matplotlib.pyplot as plt

khoa = ["CNTT", "Kinh tế", "Cơ khí", "Điện tử", "Xây dựng"]
so_sinh_vien = [420, 380, 260, 300, 220]

plt.figure(figsize=(8, 5))

plt.bar(
    khoa,
    so_sinh_vien,
    color="skyblue",
    width=0.6
)

plt.title("Số lượng sinh viên theo khoa")
plt.xlabel("Khoa")
plt.ylabel("Số sinh viên")

plt.grid(axis="y", linestyle="--", linewidth=0.5)

plt.show()
