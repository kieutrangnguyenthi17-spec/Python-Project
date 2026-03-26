n =int(input("Nhập độ dài list: "))
lst=[]
for i in range(n):
    x=int(input("Nhập list: "))
    lst.append(x)
lst_sole=[x for x in lst if x%2!=0]
lst_sole.sort(reverse=True)
print(lst_sole)
lst_sochan=[x for x in lst if x%2==0]
lst_sochan.sort()
lst_sole.sort(reverse=True)
print(lst_sole)
print(lst_sochan)