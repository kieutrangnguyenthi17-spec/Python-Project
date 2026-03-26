# 5. Sử dụng bộ dữ liệu wind.data thực hiện các yêu cầu sau:
# a.Đọc dữ liệu từ tập tin đã cho
# b.Hợp nhất ba cột đầu tiên (Yr, Mo, Dy) bằng giá trị định dạng “yyyy-MM-dd” với tên cột “Yr_Mo_Dy”
# c.Đặt cột mới vừa phát sinh ở câu trên làm chỉ mục
# d.Hãy cho biết số lượng giá trị hiện có và còn thiếu ở các cột từ RPT → MAL
# e.Tính tốc độ giá trung bình của toàn bộ dữ liệu (mọi nơi và mọi thời điểm)
# f.Tạo một DataFrame có tên là loc_stats và tính tốc độ gió tối thiểu, tối đa, trung bình, độ lệch chuẩn của tốc
# g.độ giá tại mỗi vị trí trong tất cả các ngày thống kê
# h.Tìm tốc độ gió trung bình trong tháng 1 ở mỗi nơi
# Giảm dữ liệu, thống kê theo từng năm, theo tháng– năm, theo tuần – tháng– năm

import pandas as pd

# a. Đọc dữ liệu
df = pd.read_csv("wind.data", sep=r"\s+")

# ⚠️ SỬA NĂM (RẤT QUAN TRỌNG)
df["Yr"] = df["Yr"] + 1900

# b. Tạo cột ngày yyyy-MM-dd
df["Yr_Mo_Dy"] = pd.to_datetime(
    df[["Yr", "Mo", "Dy"]].rename(
        columns={"Yr": "year", "Mo": "month", "Dy": "day"}
    )
)

# c. Đặt cột ngày làm index
df = df.set_index("Yr_Mo_Dy")

print("a–c. 5 dòng đầu:")
print(df.head())

# d. Số giá trị hiện có & còn thiếu (RPT → MAL)
cols = df.loc[:, "RPT":"MAL"]
print("\nd. Số giá trị còn thiếu:")
print(cols.isna().sum())

print("\nSố giá trị hiện có:")
print(cols.notna().sum())

# e. Tốc độ gió trung bình toàn bộ dữ liệu
overall_mean = cols.mean().mean()
print("\ne. Tốc độ gió trung bình toàn bộ:")
print(overall_mean)

# f–g. Thống kê theo vị trí
loc_stats = cols.agg(["min", "max", "mean", "std"])
print("\nf–g. Thống kê theo vị trí:")
print(loc_stats)

# h. Tốc độ gió trung bình tháng 1 ở mỗi nơi
jan_mean = cols[df.index.month == 1].mean()
print("\nh. Tốc độ gió TB tháng 1:")
print(jan_mean)

# Giảm dữ liệu
yearly = cols.resample("YE").mean()
monthly = cols.resample("ME").mean()
weekly = cols.resample("W").mean()

print("\nTrung bình theo năm:")
print(yearly.head())

print("\nTrung bình theo tháng:")
print(monthly.head())

print("\nTrung bình theo tuần:")
print(weekly.head())
