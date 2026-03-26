# 2. Sử dụng bộ dữ liệu chipotle.tsv thực hiện các yêu cầu sau:
# a. Đọc dữ liệu từ tập tin đã cho
# b.Liệt kê những sản phẩm có giá hơn 10$ (lược bỏ những dòng trùng tên sản phẩm)
# c.Sắp xếp các sản phẩm theo tên
# d.Tìm sản phẩm có giá cao nhất trong danh sách
# e.Cho biết sản phẩm “Veggie Salad Bowl” xuất hiện trong bao nhiêu đơn hàng với tổng số lượng được đặt
# f.Vẽ biểu đồ histogram cho 5 sản phẩm được mua nhiều nhất với tần suất mua
# g.Vẽ biểu đồ scatter với số lượng mặt hàng được đặt hàng trên mỗi đơn hàng

import pandas as pd
import matplotlib.pyplot as plt

# a. Đọc dữ liệu
df = pd.read_csv("chipotle.tsv", sep="\t")
print("a. 5 dòng đầu:")
print(df.head())

# b. Sản phẩm giá > 10$
df['item_price'] = df['item_price'].str.replace('$','', regex=False).astype(float)
products_over_10 = df[df['item_price'] > 10][['item_name','item_price']].drop_duplicates()

print("\nb. Sản phẩm giá > 10$")
print(products_over_10)

# c. Sắp xếp theo tên
sorted_products = df[['item_name','item_price']].drop_duplicates().sort_values('item_name')
print("\nc. Sản phẩm sắp xếp theo tên")
print(sorted_products)

# d. Sản phẩm giá cao nhất
max_price_product = df.loc[df['item_price'].idxmax()]
print("\nd. Sản phẩm đắt nhất")
print(max_price_product)

# e. Veggie Salad Bowl
veggie = df[df['item_name'] == 'Veggie Salad Bowl']
so_don_hang = veggie['order_id'].nunique()
tong_so_luong = veggie['quantity'].sum()

print("\ne. Veggie Salad Bowl")
print("Số đơn hàng:", so_don_hang)
print("Tổng số lượng:", tong_so_luong)

# f. Histogram – 5 sản phẩm mua nhiều nhất
top5 = df.groupby('item_name')['quantity'].sum().sort_values(ascending=False).head(5)

plt.figure()
plt.hist(top5, bins=5)
plt.title("Histogram – Top 5 sản phẩm mua nhiều nhất")
plt.xlabel("Số lượng mua")
plt.ylabel("Tần suất")
plt.show()

# g. Scatter – số lượng mặt hàng mỗi đơn
items_per_order = df.groupby('order_id')['quantity'].sum()

plt.figure()
plt.scatter(items_per_order.index, items_per_order.values)
plt.title("Scatter – Số lượng mặt hàng mỗi đơn")
plt.xlabel("Order ID")
plt.ylabel("Tổng số lượng")
plt.show()
