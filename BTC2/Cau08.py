print("Nhập các số!")
max=None
while True:
    x=float(input("Nhập số: "))
    if x==0:
        break
    if max is None or x>max:
        max=x
if max is None:
    print("Không có số nào")
else: print("Giá trị lớn nhất là:",max)