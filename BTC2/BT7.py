
def giai_thua(x):
    result = 1
    for i in range(1, x+1):
        result *= i
    return result

# P(n,k) = n! / (n-k)!
def hoan_vi(n, k):
    return giai_thua(n) // giai_thua(n - k)

# C(n,k) = n! / (k! * (n-k)!)
def to_hop(n, k):
    return giai_thua(n) // (giai_thua(k) * giai_thua(n - k))

n = int(input("Nhập n: "))
k = int(input("Nhập k: "))

print(f"Số hoán vị chập {k} của {n} phần tử là: {hoan_vi(n, k)}")
print(f"Số tổ hợp C({n}, {k}) là: {to_hop(n, k)}")
