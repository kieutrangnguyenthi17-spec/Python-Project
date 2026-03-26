n = int(input("Nhập kích thước ma trận n: "))
matrix = []

for i in range(n):
    row = []
    for j in range(n):
        val = int(input(f"Nhập phần tử [{i+1}][{j+1}]: "))
        row.append(val)
    matrix.append(row)  
tong = 0
for i in range(n):
    for j in range(n):
        tong += matrix[i][j]

print("Tổng các phần tử trong ma trận là:", tong)
