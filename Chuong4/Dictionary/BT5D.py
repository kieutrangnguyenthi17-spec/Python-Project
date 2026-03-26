mydict = {}
count = 0
n = int(input("Nhập n: "))

for _ in range(n):
    while True:
        name = input("Nhập tên học sinh: ")
        if name == "":
            print("Tên không được để trống! Nhập lại.")
            continue
        break
    while True:
        try:
            score = int(input("Nhập điểm: "))
            if score < 0 or score > 10:
                print("Điểm không hợp lệ! Nhập lại.")
                continue
            break
        except ValueError:
            print("Điểm phải là số nguyên!")

    mydict[name] = score

for name in mydict:
    if mydict[name] == 8 or mydict[name] == 10:
        count += 1
print(mydict)
print("Số lượng học sinh đạt mốc điểm 8 và 10:", count)
