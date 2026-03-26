import numpy as np
arr=np.random.uniform(-10,10,size=20)
positive_num=arr[(arr>0)& (arr % 1 == 0)]
print(arr)
print(positive_num)