def KiemTra(n):
    if n % 2 == 0:
        return 1
    else: return 0
def TinhTongChan(a, b):
    if a > b:
        return 0
    sum = 0
    for x in range(a, b + 1):
        if KiemTra(x):
            sum += x
    return sum
def main():
    a = int(input("Nhập a: "))
    b = int(input("Nhập b: "))
    result = TinhTongChan(a, b)
    print("Kết quả: ", result)
main()