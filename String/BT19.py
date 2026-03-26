#19. Viết chương trình để chuyển đổi một xâu ký tự thành mã ASCII và ngược lại.
def chuyen_xau_sang_ascii(xau):
    return [ord(ky_tu) for ky_tu in xau]
def chuyen_ascii_sang_xau(danh_sach_ascii):
    return ''.join(chr(ma) for ma in danh_sach_ascii)
def main():
    xau = input("Nhập xâu ký tự: ")
    danh_sach_ascii = chuyen_xau_sang_ascii(xau)
    print("Mã ASCII tương ứng:", danh_sach_ascii)

    xau_chuyen_nguoc = chuyen_ascii_sang_xau(danh_sach_ascii)
    print("Xâu ký tự sau khi chuyển ngược lại:", xau_chuyen_nguoc)
main()
