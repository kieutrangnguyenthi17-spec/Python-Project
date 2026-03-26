n = int(input("Nhập n:"))
lst=[]
lst_bp=[]
for i in range(n+1):
    lst.append(i)
for i in range(1,n+1):
    if i**2<n:
        lst_bp.append(i**2)
print("List ban đầu: ", lst)
print("List bình phương: ", lst_bp)