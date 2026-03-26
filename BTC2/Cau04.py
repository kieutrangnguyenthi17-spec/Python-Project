LT=float(input("Nhập điểm lý thuyết: "))
TH=float(input("Nhập điểm thực hành: "))
while LT<0 or LT>10:
    print("Nhập lại!")
    LT = float(input("Nhập điểm lý thuyết : "))
while TH<0 or TH>10:
    print("Nhập lại!")
    TH = float(input("Nhập điểm thực hành: "))
ĐTB=(LT+TH)/2
print("Điểm trung bình: ",ĐTB)

