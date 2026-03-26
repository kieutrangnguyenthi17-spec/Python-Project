# decimal -> binary
q = int(input("Nhập số nguyên thập phân: "))

if q == 0:
    result = "0"
else:
    result = ""
    while q > 0:
        r = q % 2
        result = str(r) + result  # nối r vào đầu chuỗi result
        q = q // 2  # chia lấy phần nguyên

print("Số nhị phân tương ứng là:", result)
