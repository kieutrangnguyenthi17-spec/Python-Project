n=float(input("Nhập hiệu quả làm việc: "))
if n==0.0:
    print("unacceptable")
    print("Tiền thưởng =",2400*n)
elif n==0.4:
    print("acceptable")
    print("Tiền thưởng =",2400*n)
elif n>=0.6:
    print("meritorious")
    print("Tiền thưởng =",2400*n)
else: print("Vui lòng nhập lại!")
