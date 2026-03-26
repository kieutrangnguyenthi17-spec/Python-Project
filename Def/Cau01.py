#Viết hàm tên KiemTra có chức năng kiểm tra một số nguyên n là số chẵn hay số lẻ? Trả về 1 – chẵn, 0 – lẻ
def kiemtra(n):
    if n % 2 == 0:
        return 1
    else: return 0
n=int(input("Nhập n: "))
print(kiemtra(n))