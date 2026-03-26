n =int(input("Nhập độ dài list: "))
lst=[]
def is_prime(n):
    if n<2: return False
    for i in range(2,n):
        if n % i == 0: return False
    return True
for i in range(n):
    x=int(input("Nhập list: "))
    lst.append(x)
lst_isprime=[]
for i in range(n):
    if(is_prime(lst[i])):
        lst_isprime.append(lst[i])
print(lst_isprime)