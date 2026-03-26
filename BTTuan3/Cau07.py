n = int(input("Nhập độ dài list: "))
k = int(input("Nhập số nguyên k: "))
lst = []
for i in range(n):
    x = float(input(f"Nhập phần tử thứ {i}: "))
    lst.append(x)
lst_k=[x for x in lst if x!=k]
lst=lst_k
print(lst)