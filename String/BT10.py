s=input("Nhập chuỗi: ")
max_count = 0
max_char = ''
for char in s:
    count = s.count(char)  # đếm số lần char xuất hiện trong s
    if count > max_count:
        max_count = count
        max_char = char

print(f"Ký tự xuất hiện nhiều nhất là '{max_char}' với số lần {max_count}")
