from collections import Counter
n =int(input("Nhập độ dài list: "))
lst=[]
for i in range(n):
    x=int(input("Nhập list: "))
    lst.append(x)
dem_phan_tu = Counter(lst)
lst_found = [x for x in lst if dem_phan_tu[x] == 1]
print(lst_found)