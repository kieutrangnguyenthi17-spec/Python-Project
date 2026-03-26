#18. Viết chương trình để tìm tất cả các xâu con lặp lại của một xâu ký tự.
def tim_xau_con_lap_lai(xau):
    dem_xau_con = {}
    n = len(xau)

    for length in range(1, n):
        for i in range(n - length + 1):
            xau_con = xau[i:i + length]
            if xau_con in dem_xau_con:
                dem_xau_con[xau_con] += 1
            else:
                dem_xau_con[xau_con] = 1
    ket_qua = [x for x, dem in dem_xau_con.items() if dem > 1]
    return ket_qua
def main():
    xau = input("Nhập xâu ký tự: ")
    cac_xau_con_lap_lai = tim_xau_con_lap_lai(xau)

    if cac_xau_con_lap_lai:
        print("Các xâu con lặp lại là:")
        for x in sorted(cac_xau_con_lap_lai):
            print(x)
    else:
        print("Không có xâu con nào lặp lại.")
main()
