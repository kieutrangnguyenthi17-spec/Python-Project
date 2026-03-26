# Sinh chuỗi nhị phân tất cả các tổ hợp độ dài n.
def sinh_nhi_phan(n, s=""):
    if len(s) == n:        # nếu chuỗi đủ độ dài thì in ra
        print(s)
        return
    sinh_nhi_phan(n, s + "0")   # thêm '0' và gọi lại hàm
    sinh_nhi_phan(n, s + "1")   # thêm '1' và gọi lại hàm

n = int(input("Nhập độ dài chuỗi nhị phân n: "))
sinh_nhi_phan(n)
