s=input("Nhập chuỗi: ")
def is_palindrome(s):
    s=s.lower().replace(" ","")
    return s == s[::-1]
def main():
    if is_palindrome(s):
        print("Chuỗi là chuỗi đối xứng.")
    else:
        print("Chuỗi không phải là chuỗi đối xứng.")
main()