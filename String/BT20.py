# Viết chương trình để đếm số lượng ký tự số, ký tự chữ cái in hoa, ký tự chữ cái thường và các ký tự đặc biệt
# trong một xâu ký tự.
def dem_ky_tu(xau):
    so_chu_so = 0
    so_chu_in_hoa = 0
    so_chu_in_thuong = 0
    so_ky_tu_dac_biet = 0

    for ky_tu in xau:
        if ky_tu.isdigit():
            so_chu_so += 1
        elif ky_tu.isupper():
            so_chu_in_hoa += 1
        elif ky_tu.islower():
            so_chu_in_thuong += 1
        else:
            so_ky_tu_dac_biet += 1

    return so_chu_so, so_chu_in_hoa, so_chu_in_thuong, so_ky_tu_dac_biet
def main():
    xau = input("Nhập xâu ký tự: ")
    chu_so, chu_in_hoa, chu_in_thuong, ky_tu_dac_biet = dem_ky_tu(xau)

    print(f"Số ký tự số: {chu_so}")
    print(f"Số ký tự chữ cái in hoa: {chu_in_hoa}")
    print(f"Số ký tự chữ cái thường: {chu_in_thuong}")
    print(f"Số ký tự đặc biệt: {ky_tu_dac_biet}")
main()
