year=int(input("Nhập tháng trong năm: "))
while year<1 or year>12:
    print("Nhập lại!")
    year = int(input("Nhập tháng trong năm: "))
if year==1 or year==12 or year==11:
    print("Mùa đông!")
elif year==2 or year==3 or year==4:
    print("Mùa xuân!")
elif year==5 or year==6 or year==7:
    print("Mùa hạ!")
else: print("Mùa thu!")

