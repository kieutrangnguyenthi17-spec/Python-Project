from math import sqrt
while True:
    a = int(input("Nhập vào số nguyên a: "))
    if a == 0:
        break
    else:
        b = int(input("Nhập vào số nguyên b: "))
        if b == 0:
            break
        else:
            c = int(input("Nhập vào số nguyên c: "))
            if c == 0:
                break
            else:
                if a == 0:
                    print(f"Nghiệm của phương trình là: x = {-c/b}")
                    break
                elif b**2 - 4*a*c < 0:
                    print(f"Phương trình vô nghiệm")
                    break
                elif b**2 - 4*a*c == 0:
                    print(f"Phương trình có nghiệm kép: x1 = x2 = {-b/2/a}")
                    break
                else:
                    print(f"Phương trình có 2 nghiệm phân biệt")
                    print(f"x1 = {(-b + sqrt(b ** 2 - 4 * a * c)) / a / 2}")
                    print(f"x2 = {(-b - sqrt(b ** 2 - 4 * a * c)) / a / 2}")
                    break