import math
n =int(input("Nhập độ dài list (n>0): "))
lst=[]
for i in range(n):
    x=int(input("Nhập list: "))
    lst.append(x)
max=lst[0]
min=lst[1]
for i in range(1,n):
    if lst[i]>max:
        max=lst[i]
    if lst[i]<min:
        min=lst[i]
print("max:",max)
print("min:",min)
