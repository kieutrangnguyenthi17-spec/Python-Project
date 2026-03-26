# 4. Thực hiện các yêu cầu sau:
# a.Tạo ba Series khác nhau có kích thước 100
# ✓ Giá trị ngẫu nhiên trong đoạn [1 .. 4]
# ✓ Giá trị ngẫu nhiêu trong đoạn [1 .. 3]
# ✓ Giá trị ngẫu nhiên trong đoạn [10000 .. 30000]
# b. Tạo một DataFrame bằng nối các Series theo cột
# c. Đổi tên các cột thành bedrs, bathrs, price_sqr_meter
# d. Tạo một cột DataFrame với giá trị của các Series, gán ‘bigcolumn’
# e.Lập chỉ mục lại cho DataFrame ở trên chuyển từ 0 → 29

import pandas as pd
import numpy as np

# a
np.random.seed(0)

s1 = pd.Series(np.random.randint(1, 5, size=100))         # bedrooms
s2 = pd.Series(np.random.randint(1, 4, size=100))         # bathrooms
s3 = pd.Series(np.random.randint(10000, 30001, size=100)) # price/m2

print("a. 5 phần tử đầu của s1:")
print(s1.head())

# b
df = pd.concat([s1, s2, s3], axis=1)
print("\nb. DataFrame ban đầu:")
print(df.head())

# c
df.columns = ['bedrs', 'bathrs', 'price_sqr_meter']
print("\nc. DataFrame sau khi đặt tên cột:")
print(df.head())

# d
df_big = pd.concat([s1, s2, s3], axis=0).to_frame(name='bigcolumn')
print("\nd. DataFrame df_big (5 dòng đầu):")
print(df_big.head())

# e
df_big.index = range(300)
print("\ne. 5 dòng cuối của df_big:")
print(df_big.tail())
