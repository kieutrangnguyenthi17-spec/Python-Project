# Sử dụng bộ dữ liệu Churn Customer, thực hiện các yêu cầu sau”
# a. Đọc dữ liệu từ tập tin đã cho, có phần header là row thứ nhất và index là trường RowNumber.
# b. Thống kê mô tả đối với các trường trong bảng dữ liệu này.
# c. Tính trung bình điểm CreditScore theo Geography.
# d. Phân đều Age thành 05 nhóm độ tuổi sao cho mỗi nhóm chiếm 20% số quan sát.
# e. Vẽ biểu đồ barchart thống kê số lượng khách hàng theo nhóm độ tuổi vừa tạo được.
#a
import pandas as pd
import matplotlib.pyplot as plt

# Đọc dữ liệu
df = pd.read_csv("Churn_Modelling.csv", index_col="RowNumber")

print(df.head())
#b
print(df.describe())
#c
print(df.describe(include="all"))