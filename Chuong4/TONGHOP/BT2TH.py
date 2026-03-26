# 2. Đếm số lần xuất hiện của các chữ cái (không kể dấu câu, ví dụ: .,–) được dùng trong một câu. Ví dụ:
# “An eye for an eye makes the whole world blind. – Mahatma Gandhi”1
# Câu này có số lần xuất hiện của ‘A’: 1 lần, ‘a’: 6 lần, ‘b’: 1 lần...
# Gợi ý: Có thể dùng set và dictionary kết hợp với vòng lặp để đếm (dictionary dùng để lưu kết quả)
sentence=input("Nhập chuỗi:")
count={}
for ch in sentence.lower():
    if ch.isalpha():
        if ch in count:
            count[ch]+=1
        else:
            count[ch]=1
print("Result: ")
print(count)
