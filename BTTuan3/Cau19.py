def count_coin_change_ways(N, S):
    """
    Tính số cách đổi giá trị N từ tập hợp các đồng xu S.
    Thứ tự các đồng xu không quan trọng.

    Args:
        N (int): Tổng giá trị cần đổi.
        S (list): List chứa giá trị của các đồng xu có sẵn.

    Returns:
        int: Tổng số cách có thể đổi.
    """

    # 1. Khởi tạo mảng DP (Kích thước N + 1)
    # dp[i] lưu trữ số cách để tạo ra tổng i
    dp = [0] * (N + 1)

    # 2. Giá trị khởi tạo: 1 cách để tạo ra tổng 0 (không dùng đồng xu nào)
    dp[0] = 1

    # 3. Lặp và cập nhật mảng DP
    # Lặp qua từng đồng xu (coin) để tránh đếm trùng tổ hợp
    for coin in S:

        # Lặp qua từng tổng giá trị i (bắt đầu từ giá trị của đồng xu)
        for i in range(coin, N + 1):

            # Công thức truy hồi:
            # Số cách mới = (Cách đã có) + (Cách đạt được i - coin)
            dp[i] += dp[i - coin]

    # Kết quả là số cách tại chỉ số N
    return dp[N]

# --- VÍ DỤ MINH HỌA ---

N_target = 10
S_coins = [2, 5, 3, 6]

result = count_coin_change_ways(N_target, S_coins)

print(f"Tổng giá trị N cần đổi: {N_target}")
print(f"Các loại đồng xu S: {S_coins}")
print(f"\nCó **{result}** cách duy nhất để đổi {N_target} xu.")
# Kết quả: 5