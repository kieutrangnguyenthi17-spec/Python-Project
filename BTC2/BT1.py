import math

a = int(input("Nhập số a: "))
b = int(input("Nhập số b: "))

def ktnt(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

dem = 0
for i in range(a, b + 1):
    if ktnt(i):
        dem += 1

print("Số lượng số nguyên tố:", dem)