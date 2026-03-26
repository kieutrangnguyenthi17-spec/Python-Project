def fibonacci(n):
    fib = [0, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib

def tong_fibo_chia_het_3(n):
    fibo = fibonacci(n)
    tong = sum(x for x in fibo if x % 3 == 0)
    return tong

n = int(input("Nhập số lượng số Fibonacci cần xét: "))
result = tong_fibo_chia_het_3(n)
print(f"Tổng các số Fibonacci chia hết cho 3 trong {n} số đầu tiên là: {result}")
