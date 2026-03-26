a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))
c = int(input("Nhập số thứ ba: "))
numbers=[]
for num in [a,b,c]:
    if abs(num)<10:
        numbers.append(num)
print(*numbers) #in từng phần tử k có [ ]