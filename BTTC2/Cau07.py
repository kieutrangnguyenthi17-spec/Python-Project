from math import floor
year=int(input("Nhập năm:"))
day_of_the_week=(year + floor((year - 1)/4)-floor((year - 1)/100)+floor((year - 1)/400))%7
days=["Chủ nhật","Thứ hai","Thứ ba","Thứ tư","Thứ năm","Thứ sáu","Thứ bảy"]
print(f"Ngày 1 tháng 1 năm {year} là {days[day_of_the_week]}")
