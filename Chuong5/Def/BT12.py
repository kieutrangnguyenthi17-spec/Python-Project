import math

def cos_taylor(x):
    result = 1.0       # số hạng đầu tiên
    term = 1.0
    n = 1

    while abs(term) > 1e-10:
        term = ((-1)**n) * (x**(2*n)) / math.factorial(2*n)
        result += term
        n += 1

    return result

def main():
    x = float(input("Nhập x: "))
    print("cos(x) bằng Taylor =", cos_taylor(x))
    print("cos(x) thông thường:", math.cos(x))

main()

