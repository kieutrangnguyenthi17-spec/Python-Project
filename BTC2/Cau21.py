import math
n=int(input("Nhập độ dài list:"))
lst=[]
for i in range(n):
     element = input(f"Nhập phần tử thứ {i+1}:")
     lst.append(element)
print(lst)
max_value=-1
for x in lst:
    num=int(x)
    if num%5==0:
        max_value=max(max_value,num)
print(max_value)

