#17. Viết chương trình để tìm tất cả các xâu con khác nhau của một xâu ký tự.
def tim_tat_ca_xau_con_khac_nhau(xau):
    tap_xau_con = set()
    n = len(xau)

    for i in range(n):
        for length in range(1, n - i + 1):
            xau_con = xau[i:i + length]
            tap_xau_con.add(xau_con)

    return tap_xau_con
def main():
    xau = input("Nhập xâu ký tự: ")
    cac_xau_con = tim_tat_ca_xau_con_khac_nhau(xau)

    print("Tất cả các xâu con khác nhau là:")
    for x in sorted(cac_xau_con):  #
        print(x)
main()
