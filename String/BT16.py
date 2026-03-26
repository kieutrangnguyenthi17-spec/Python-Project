#16. Viết chương trình để tìm xâu con dài nhất chứa tất cả các ký tự trong một xâu ký tự.
def tim_xau_con_dai_nhat_chua_tat_ca_ky_tu(xau):
    n = len(xau)
    tap_ky_tu = set(xau)
    for length in range(n, 0, -1):
        for i in range(n - length + 1):
            xau_con = xau[i:i + length]
            if set(xau_con) == tap_ky_tu:
                return xau_con
    return ""
def main():
    xau = input("Nhập xâu: ")
    xau_con = tim_xau_con_dai_nhat_chua_tat_ca_ky_tu(xau)
    if xau_con:
        print("Xâu con dài nhất chứa tất cả các ký tự là:", xau_con)
    else:
        print("Không tìm thấy xâu con chứa tất cả các ký tự.")
main()
