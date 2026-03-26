n = int(input("Nhập số nguyên dương n: "))
print(f"Ước số của số nguyên {n}:")
for i in range(1,n+1):
    if(n%i==0):
        print(i,end=" ")