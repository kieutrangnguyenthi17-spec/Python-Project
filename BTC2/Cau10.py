x = float(input("Nhập số: "))
while x<0:
    print("Nhập lại!")
    x=float(input("Nhập số: "))
tong = 0
temp = str(x).replace(".", "")
for i in temp:
        tong+=int(i)
print("Tổng: ",tong)
