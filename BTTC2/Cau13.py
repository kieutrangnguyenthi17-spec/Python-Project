
a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))
c = int(input("Nhập số thứ ba: "))
songuyen=[]
for num in [a,b,c]:
    if num>0:
        songuyen.append(num)
minnum=min(songuyen)
if minnum is not None:
    print("Giá trị dương nhỏ nhất: ",minnum)
else: print("không có giá trị dương nhỏ nhất trong 3 số")