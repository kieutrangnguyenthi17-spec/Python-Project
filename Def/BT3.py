# Số nguyên tố là số nguyên lớn hơn 1 và chỉ chia hết cho 1 và chính số đó. Viết một hàm với chức năng là kiểm
# tra xem tham số đầu vào của hàm đó có phải là số nguyên tố không. Hàm này sẽ tính toán và trả về True nếu đó
# là số nguyên tố và ngược lại thì trả về False. Viết chương trình chính (main) để đọc một số nguyên từ người
# dùng và hiển thị thông điệp chỉ ra số vừa nhập có phải là số nguyên tố không?

import math
def SNT(n):
    if n<2: return False
    for i in range(2,int(math.sqrt(n)+1)):
        if n%i==0: return False
    return True
def main():
    n=int(input("Nhập n: "))
    if(SNT(n)):
        print(f"{n} là số nguyên tố")
    else: print(f"{n} khng là số nguyên tố")
main()