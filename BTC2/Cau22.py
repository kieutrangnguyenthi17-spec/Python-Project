n=int(input("Nhập độ dài list:"))
A=int(input("Nhập A:"))
lst=[]
for i in range(n):
     element = int(input(f"Nhập phần tử thứ {i+1}:"))
     lst.append(element)
print(lst)
i=len(lst)-1
while i>=0:
    if lst[i]>A:
        del lst[i]
    i-=1
print(lst)
