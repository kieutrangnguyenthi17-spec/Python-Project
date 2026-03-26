th=int(input("Nhập thứ trong tuần: "))
while th<1 or th>7:
    print("Nhập lại!")
    th = int(input("Nhập thứ trong tuần: "))
if th==1:
    print("Sunday!")
elif th==2:
    print("Monday!")
elif th == 3:
    print("Tuesday!")
elif th==4:
    print("Wednesday!")
elif th==5:
    print("Thursday!")
elif th==6:
    print("Friday!")
else: print("Saturday!")

