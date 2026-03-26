n =int(input("Nhập độ dài list: "))
lst=[]
for i in range(n):
    x=int(input("Nhập list: "))
    lst.append(x)
lst_soam=[x for x in lst if x<0]
lst_soam.sort(reverse=True)
print(lst_soam)