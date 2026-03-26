N=int(input("Nhập N: "))
temp=str(N)
sc=0
sl=0
for i in temp:
    if i%2==0:
        sc+=1
    else:
        sl+=1
print("Số chẵn: ",sc)
print("Số chẵn: ",sl)