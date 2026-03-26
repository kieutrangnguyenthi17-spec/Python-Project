def thay_the_ky_tu(xau, ky_tu_cu, ky_tu_moi):
    xau_moi = xau.replace(ky_tu_cu, ky_tu_moi)
    return xau_moi
def main():
    xau_goc = input("Nhập chuỗi: ")
    ky_tu_cu = input()
    ky_tu_moi = input()

    xau_moi = thay_the_ky_tu(xau_goc, ky_tu_cu, ky_tu_moi)
    print("Xâu gốc:", xau_goc)
    print("Xâu sau khi thay thế:", xau_moi)
main()    