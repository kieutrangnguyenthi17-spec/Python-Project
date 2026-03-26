#Giống câu 14
n = 7
lst=[]
for i in range(n):
    x=int(input("Nhập nhiệt độ: "))
    lst.append(x)
tong_nhiet_do=sum(lst)
tb=tong_nhiet_do/n
print("Nhiệt độ tb:", tb)
lst_ss=[x for x in lst if x>tb]
print(len(lst_ss))
