n =int(input("Nhập độ dài list: "))
lst=[]
for i in range(n):
    x=int(input("Nhập list: "))
    lst.append(x)
for i in range(n):
    if lst[i]<0:
        print(f"vị trí số âm đầu tiên: {i}")
        break