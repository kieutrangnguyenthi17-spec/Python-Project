#Viết chương trình để tìm tất cả các xâu con của một xâu ký tự có độ dài lớn hơn hoặc bằng một giá trị cho
#trước.
def tim_xau_con(xau, do_dai_toi_thieu):
    ket_qua = []
    n = len(xau)

    for i in range(n):
        for length in range(do_dai_toi_thieu, n - i + 1):
            xau_con = xau[i:i + length]
            ket_qua.append(xau_con)

    return ket_qua
def main():
    xau=input("Nhập xâu: ")
    do_dai_toi_thieu = int(input())

    cac_xau_con = tim_xau_con(xau, do_dai_toi_thieu)
    print("Các xâu con có độ dài >= ", do_dai_toi_thieu, " là:")
    for x in cac_xau_con:
        print(x)
main()