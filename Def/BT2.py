#  Viết chương trình tính trung vị của 3 điểm. Hãy định nghĩa một hàm nhận 3 tham số ngõ vào và trả về kết quả là
# trung vị của các điểm đã nhận. Viết chương trình chính (main) để đọc 3 giá trị này từ người dùng và hiển thị kết
# quả lên màn hình.
def trungvi(a,b,c):
    return sorted([a,b,c])[1]
def main():
    a=int(input("Nhập số a: "))
    b=int(input("Nhập số b: "))
    c=int(input("Nhập số c: "))
    print("Trung vị của 3 số là:",trungvi(a,b,c))
main()