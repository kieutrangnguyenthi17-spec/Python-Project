n = int(input("Nhập độ dài list: "))
k = int(input("Nhập số nguyên k: "))
lst = []
for i in range(n):
    x = float(input(f"Nhập phần tử thứ {i}: "))
    lst.append(x)
boi=[x for x in lst if x != 0 and x%k==0]
uoc=[x for x in lst if x != 0 and k%x==0]
print(uoc)
print(boi)