s=input("Nhập chuỗi: ")
n=input("Nhập chuỗi con cần tìm: ")

def xh(s,n):
    count = 0
    for ch in s:
        if ch==n:
            count=count+1
    return count
def main():
    print(xh(s,n))
main()