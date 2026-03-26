n = int(input("Nhập độ dài list: "))
k = int(input("Nhập số nguyên k: "))
lst = []

for i in range(n):
    x = float(input(f"Nhập phần tử thứ {i}: "))
    lst.append(x)

count = 0
found = False

for i in range(n):
    if lst[i] < 0:
        count += 1
        if count == k:
            print(f"Vị trí phần tử âm thứ {k} trong list là: {i}")
            found = True
            break

if not found:
    print(f"Không tìm thấy phần tử âm thứ {k} trong list.")
