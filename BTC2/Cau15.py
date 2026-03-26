print("Nhập chuỗi 8 bit nhị phân (nhấn Enter hoặc khoảng trắng để dừng):")

while True:
    bits = input("Nhập 8 bit: ").strip()
    if bits == "" or bits == " ":
        print("Dừng chương trình.")
        break

    if len(bits) > 8:
        print("Cảnh báo: Chuỗi nhập vào có hơn 8 bit. Vui lòng nhập lại.")
        continue

    # Kiểm tra chuỗi chỉ gồm 0 và 1
    if any(c not in '01' for c in bits):
        print("Chuỗi nhập không hợp lệ, chỉ được chứa 0 và 1.")
        continue

    count_ones = bits.count('1')
    print("Bạn đang tính bit parity chẵn.")

    # Tính bit parity chẵn
    if count_ones % 2 == 0:
        parity_bit = 0
    else:
        parity_bit = 1

    print(f"Chuỗi: {bits} | Số bit 1: {count_ones} | Bit parity chẵn: {parity_bit}")
    print("---")
