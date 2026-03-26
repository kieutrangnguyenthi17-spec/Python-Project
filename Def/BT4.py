# Định nghĩa một hàm nextPrime nhằm tìm và trả về kết quả là số nguyên tố xuất hiện đầu tiên mà lớn hơn số n. Giá trị
# số n sẽ được gán như là tham số ngõ vào duy nhất của hàm. Viết chương trình chính (main) để đọc một số nguyên từ
# người dùng và hiển thị số nguyên tố đầu tiên và lớn hơn số người dùng vừa nhập.
import math
def Prime(n):
    if n<2: return False
    for i in range(2,int(math.sqrt(n)+1)):
        if n%i==0: return False
    return True
def nextPrime(n):
    n+=1
    while not Prime(n):
        n+=1
    return n
def main():
    n=int(input("Nhập n: "))
    print(nextPrime(n))
main()