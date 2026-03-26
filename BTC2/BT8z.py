def max_subarray_sum(arr):
    max_ending_here = max_so_far = arr[0]

    for x in arr[1:]:
        # Cập nhật tổng lớn nhất kết thúc tại phần tử này
        max_ending_here = max(x, max_ending_here + x)
        # Cập nhật tổng lớn nhất toàn dãy
        max_so_far = max(max_so_far, max_ending_here)

    return max_so_far


# Nhập dãy số (cách nhau bởi dấu cách)
arr = list(map(int, input("Nhập dãy số, cách nhau bằng dấu cách: ").split()))

result = max_subarray_sum(arr)
print("Tổng lớn nhất của dãy con liên tiếp là:", result)
