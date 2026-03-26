a = int(input("Nhập số nguyên thứ nhất: "))
b = int(input("Nhập số nguyên thứ hai: "))
c = int(input("Nhập số nguyên thứ ba: "))

even_numbers = []

for num in [a, b, c]:
    if num % 2 == 0:
        even_numbers.append(num)

if even_numbers:
    maxnum = max(even_numbers)
    print("Số chẵn lớn nhất là:", maxnum)
else:
    print("Không có số chẵn trong 3 số")
