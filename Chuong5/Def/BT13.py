def ChuanHoa(s):
    words=s.split()
    result = []
    for w in words:
        result.append(w[0].upper()+w[1:].lower())

    return " ".join(result)
def main():
    s=input("Nhập chuỗi:")
    print(ChuanHoa(s))
main()
