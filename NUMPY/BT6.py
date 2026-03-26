import numpy as np
a= int(input("Nhập a:"))
b = int(input("Nhập b:"))
arr=a+(b-a)*np.random.rand(10)
print(f"Mảng 10 số thực ngẫu nhiên trong {a} và {b}:")
print(arr)