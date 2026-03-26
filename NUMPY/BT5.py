import numpy as np
a= int(input("Nhập a:"))
b = int(input("Nhập b:"))
arr=np.linspace(a,b,22)[1:-1]
print(f"Mảng 20 số thực trong {a} và {b}:")
print(arr)
