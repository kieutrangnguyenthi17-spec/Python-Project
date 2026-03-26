n =int(input("Nhập độ dài list: "))
lst=[]
tong=0
for i in range(n):
    x=int(input("Nhập list: "))
    lst.append(x)
for x in lst:
    tong+=x
print("Trung bình cộng của list: ",tong/n)