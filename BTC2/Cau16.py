n=float(input("Nhập số nguyên dương:"))
i=1
S1=S2=S3=S4=0
while i<=n:
    m = 1
    S_mau=0
    while m<=i:
        S_mau+=m
        m+=1
    S1+=1/S_mau
    S2+=1/(i*(i+1))
    S3+=i/(i+1)
    S4+=(2*i+1)/(2*i+2)
    i+=1
print(f"S1={S1}\nS2={S2}\nS3={S3}\nS4={S4}")


