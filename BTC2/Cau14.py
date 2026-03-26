import math
points = []
print("Nhập tọa độ 3 điểm của đa giác:")

for i in range(3):
    while True:  # vòng lặp để đảm bảo nhập đúng số
        try:
            x = float(input(f"Nhập x điểm {i+1}: "))
            y = float(input(f"Nhập y điểm {i+1}: "))
            break  # nếu nhập đúng thì thoát vòng lặp while
        except ValueError:
            print("Vui lòng nhập số thực hợp lệ cho x và y.")

    points.append((x, y))

# Tính chu vi như bình thường
perimeter = 0
for i in range(len(points) - 1):
    x1, y1 = points[i]
    x2, y2 = points[i + 1]
    dist = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    perimeter += dist

# Cộng thêm khoảng cách từ điểm cuối về điểm đầu
x_start, y_start = points[0]
x_end, y_end = points[-1]
dist = math.sqrt((x_end - x_start) ** 2 + (y_end - y_start) ** 2)
perimeter += dist

print("\nDanh sách các điểm đã nhập:")
for idx, (x, y) in enumerate(points, start=1):
    print(f"Điểm {idx}: ({x}, {y})")

print(f"\nChu vi đa giác là: {perimeter}")
