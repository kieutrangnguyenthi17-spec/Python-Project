# Viết chương trình cho phép người dùng có thể chuyển đổi giá trị giữa các hệ thống số như hệ 2, hệ 10 và hệ 16. Nếu
# người dùng lựa chọn hệ thống số không phù hợp với các hệ mà chương trình hỗ trợ thì chương trình sẽ in ra một
# dòng thông báo. Hãy định nghĩa một số hàm chức năng khác nhau để thực hiện chuyển đổi giá trị từ sang hệ thập
# phân, và hệ thập phân sang nhị phân hoặc thập lục. Chương trình chính (main) sẽ đọc các hệ cơ bản và giá trị số
# muốn chuyển đổi từ người sử dụng.
def to_decimal(value, base):
    return int(value, base)

def from_decimal(value, base):
    if base == 2:
        return bin(value)[2:]
    elif base == 16:
        return hex(value)[2:].upper()
    else:
        return str(value)

def main():
    value = input("Nhập số cần đổi: ")
    base_from = int(input("Hệ nguồn (2, 10, 16): "))
    base_to = int(input("Hệ đích (2, 10, 16): "))

    # kiểm tra hệ có hỗ trợ không
    if base_from not in (2, 10, 16) or base_to not in (2, 10, 16):
        print("Hệ không hỗ trợ!")
        return

    # Bước 1: đổi về hệ 10 (decimal)
    try:
        decimal_value = to_decimal(value, base_from)
    except ValueError:
        print("Giá trị không hợp lệ cho hệ nguồn!")
        return

    # Bước 2: đổi từ hệ 10 sang hệ đích
    result = from_decimal(decimal_value, base_to)
    print("Kết quả:", result)

main()



