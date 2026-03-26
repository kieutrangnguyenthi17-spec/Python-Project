s=input("Nhập chuỗi: ")
str=""
for c in s:
    if c not in str:
        str+=c
print(str)
