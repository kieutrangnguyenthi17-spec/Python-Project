# Viết hàm nhận vào một tham số là điện năng tiêu thụ mỗi ngày của một thiết bị. Hàm kiểm tra thiết bị này có
# tiết kiệm điện hay không và in ra thông báo. Biết rằng nếu điện năng tiêu thụ mỗi ngày < 10 kWh được gọi là tiết
# kiệm.
def ĐNTT(n):
    if n<10: return print("Tiết kiệm điện")
    else: print("Không tiết kiệm điện")
def main():
    n=int(input("Nhập điện năng tiêu thụ mỗi ngày của 1 thiết bị: "))
    ĐNTT(n)
main()