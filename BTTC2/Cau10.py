a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))
c = int(input("Nhập số thứ ba: "))
d = int(input("Nhập số thứ tư: "))
e = int(input("Nhập số thứ năm: "))

soam = 0
soduong = 0
sobangkhong = 0

for num in [a, b, c, d, e]:
    if num < 0:
        soam += 1
    elif num > 0:
        soduong += 1
    else:
        sobangkhong += 1

print("Có", soam, "số âm")
print("Có", soduong, "số dương")
print("Có", sobangkhong, "số bằng không")
