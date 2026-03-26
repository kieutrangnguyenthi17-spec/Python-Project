def longest_unique_substring(s):
    char_set = set()
    left = 0
    max_len = 0
    start = 0  # vị trí bắt đầu của xâu con dài nhất
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        if right - left + 1 > max_len:
            max_len = right - left + 1
            start = left
    return s[start:start + max_len]
def trunglap(s):
    str=""
    for c in s:
        if c not in str:
            str+=c
    return str
def main():
    s=input("Nhập chuỗi: ")
    print(longest_unique_substring(trunglap(s)))
main()