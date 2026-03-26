# Viết chương trình kiểm tra xem mật khẩu được khai báo là đạt tính bảo mật cao hay không? Mật khẩu được định
# nghĩa là có tính bảo mật cao khi có ít nhất 8 ký tự đối với độ dài, chứa ít nhất 1 ký tự viết thường, một ký tự viết hoa,
# và một con số. Định nghĩa một hàm kiểm tra mật khẩu và hàm này sẽ trả về True nếu mật khẩu thỏa các điều kiện ở
# trên. Ngược lại thì hàm sẽ trả về False. Viết chương trình chính (main) để đọc mật khẩu từ người dùng và thông báo
# mật khẩu đó có tính bảo mật cao hay không?

def ktra(n):
    co_thuong = False
    co_hoa = False
    co_so = False
    if len(n)<8: return False
    for ch in n:
        if ch.islower(): co_thuong = True
        if ch.isupper(): co_hoa = True
        if ch.isdigit(): co_so = True
    return co_thuong and co_hoa and co_so
def main():
    pw=input("Nhập password: ")
    if(bool(pw)): print("Bảo mật tốt!")
    else: print("Bảo mật thấp!")
main()
