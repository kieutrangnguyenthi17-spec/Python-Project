# Viết hàm giải phương trình bậc hai a𝑥2 + 𝑏𝑥 + 𝑐 = 0, với a, b, c là các tham số của hàm. Hàm trả về list chứa các
# nghiệm (list rỗng nếu vô nghiệm).
import math
def pt(a,b,c):
    lst_nghiem=[]
    if a == 0:
        if b == 0:
            return []
        else:
            lst_nghiem.append(-c / b)
            return lst_nghiem
    delta=b**2-4*a*c
    if delta<0: return []
    elif delta==0:
        print ("Phương trình có nghiệm kép")
        lst_nghiem.append(-b/(2*a))
    else:
            lst_nghiem.append((-b+math.sqrt(delta))/(2*a))
            lst_nghiem.append((-b-math.sqrt(delta))/(2*a))
    return lst_nghiem
def main():
    a=int(input("Nhập a: "))
    b=int(input("Nhập b: "))
    c=int(input("Nhập c: "))
    print("Kết quả chương trình: ",pt(a,b,c))
main()
