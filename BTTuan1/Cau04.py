#số nút= tổng chữ số %10
so_xe= int(input("Nhập số xe ( 5 chữ số): "))
tong=0
while so_xe>0:
    tong+=so_xe%10
    so_xe=so_xe//10
nut= tong%10
print(nut)