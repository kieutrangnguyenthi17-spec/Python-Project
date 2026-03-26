n=float(input("Nhập số nguyên dương:"))
i=1
S1=S2=0
while i<=n:
    S1 += i / (i + 1)
    S2 += (2 * i + 1) / (2 * i + 2)
    i += 1
print(f"S1={S1}\nS2={S2}\n")