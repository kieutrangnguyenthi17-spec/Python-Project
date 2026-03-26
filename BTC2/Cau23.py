n=int(input("Nhập độ dài list: "))
lst=[]
for i in range(n):
    x=float(input(f"Nhập phần tử thứ {i+1}:"))
    lst.append(x)
lst.sort()
print("List sau khi sắp xếp tăng dần:", lst)
B = float(input("Nhập số B cần chèn: "))
pos=len(lst)
for i in range(len(lst)):
    if lst[i]>B:
        pos=i
        break
lst.insert(pos, B)
print(f"Mảng sau khi chèn: ",lst)