a = int(input("Nhập a: "))
b = int(input("Nhập b: "))
sochan=0
for num in [a,b]:
    if num % 2 == 0:
        sochan+=1
if(sochan == 2):
    print("a va b la 2 so chan")
elif(sochan == 1):
    print("chi co mot so chan")
else: print("a,b la hai so le")