def DienNang(P):
    if P<2: return 5
    elif P>=2 and P<4: return 4
    elif P>=4 and P<6: return 3
    elif P>=6 and P<10: return 2
    else: return 1
def main():
    P=int(input("Nhập điện năng tiêu thụ mỗi ngày của 1 thiết bị: "))
    if DienNang(P)<3: print("Không tiết kiệm điện")
    else: print("Tiết kiệm điện")
main()