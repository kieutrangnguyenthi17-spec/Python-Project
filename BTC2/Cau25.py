# 5. Viết chương trình tính căn bậc hai của một số x. Sử dụng phương pháp Newton để tính toán và hiển thị căn bậc
# hai của một số x được nhập bởi người dùng. Thuật toán Newton như sau:
# Đọc số x từ bàn phím
# Khởi tạo guess bằng x/2
# While guess không thỏa điều kiện do
# Cập nhật giá trị guess bằng với trung bình của guess và x/guess.
# Khi thuật toán chạy hoàn chỉnh thì guess chứa một giá trị xấp xỉ với căn bậc hai của x, giá trị của phép xấp xỉ sẽ phụ
# thuộc vào điều kiện thỏa mãn mà người dùng đặt. Trong bài tập này thì guess được xem là thỏa mãn khi giá trị tuyệt
# đối của guess*guess so với x nhỏ hơn hoặc bằng 10-12.
x= int(input("Nhập x:"))
guess=x/2
while abs(guess*guess-x)>1e-12: #10^-12
    guess = (guess + x / guess) / 2

print("Căn bậc hai xấp xỉ của x là:", guess)