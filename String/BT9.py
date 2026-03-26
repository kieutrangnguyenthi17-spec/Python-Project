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
input_str = "abcabcbb"
print("Xâu con dài nhất không chứa ký tự trùng:", longest_unique_substring(input_str))
