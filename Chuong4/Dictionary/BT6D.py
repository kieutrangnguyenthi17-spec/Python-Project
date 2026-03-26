s=input("Nhập chuỗi:")
count_alpha=0
count_digit=0
mycount={}
for ch in s:
    if ch.isalpha():
        count_alpha+=1
    if ch.isdigit():
        count_digit+=1
print(f"số kí tự chữ {count_alpha}, số kí tự số {count_digit}")