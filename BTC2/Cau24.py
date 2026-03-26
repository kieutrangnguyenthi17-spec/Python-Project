#Tìm N số nguyên tố đầu tiên và lưu vào 1 list. N là một số nguyên dương nhập bởi người dùng.
N=int(input("Nhập N: "))
snt=[]
def is_prime(N):
    if N<2:
        return False
    for i in range(2,int(N**0.5)+1): # = for (int i=2;i<sqrt(N);i++)
        if N%i==0:
            return False
    return True
start=2
while len(snt)<N:
    if is_prime(start):
        snt.append(start)
    start+=1

print(f"{N} số nguyên tố đầu tiên:", snt)



