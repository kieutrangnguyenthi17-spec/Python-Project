soam=0
while True:
    n=int(input("Nhập số: "))
    if(n<0):
        soam+=1
    if(n==0):
        break
print(f"có {soam} số âm")
