import math

while True:
    # Nhập số nguyên dương n
    n = int(input("Nhập số nguyên dương n: "))
    if n <= 0:
        print("Nhập lại! n phải > 0.")
        continue  # quay lại nhập n

    # Nhập các phần tử của mảng
    a = []
    sole = []

    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i+1}: "))
        a.append(x)
        if x % 2 != 0:
            sole.append(x)

    # Tìm số lẻ lớn nhất (nếu có)
    if sole:
        maxsl = max(sole)
        print(f"Số lẻ lớn nhất: {maxsl}")
    else:
        print("Không có số lẻ nào trong mảng!")

    # Hỏi người dùng có muốn tiếp tục không
    tieptuc = input("Nhấn 'c' để tiếp tục, phím khác để thoát: ")
    if tieptuc.lower() != 'c':
        print("Kết thúc chương trình.")
        break
