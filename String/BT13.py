s1 = input("Nhập chuỗi: ")
s2= input("Nhập chuỗi cần so sánh: ")
def dx(s1,s2):
    if s1[::-1]==s2:
        return True
    else:
        return False
def main():
    if dx(s1,s2): print(f"{s1} là 1 đảo ngược của {s2}")
main()