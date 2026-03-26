import math
N=int(input("Nhập số nguyên N: "))
if int(math.sqrt(N))**2 == N:
    print(N," là số chính phương")
else :
    k=math.isqrt(N)
    duoi=k**2
    tren=(k+1)**2
    CP=duoi if abs(N-duoi)<=abs(N-tren) else tren
    print("Số chính phương gần nhất: ",CP)