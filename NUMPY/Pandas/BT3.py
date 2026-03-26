
# 3. Sử dụng bộ dữ liệu u.user thực hiện các yêu cầu sau:
# a.Đọc dữ liệu từ tập tin đã cho
# b.Cho biết độ tuổi trung bình của mỗi nghề nghiệp
# c.Cho biết tỷ lệ năm trên mỗi nghề và sắp xếp từ cao đến thấp
# d.Với mỗi nghề nghiệp, hãy cho biết độ tuổi nhỏ nhất và lớn nhất
# e.Với mỗi tổ hợp của nghề nghiệp – giới tính, hãy tính tuổi trung bình
# f.Với mỗi nghề nghiệp, hãy cho biết tỷ lệ phần trăm của nam– nữ

import pandas as pd

# a. Đọc dữ liệu (ĐÚNG)
df = pd.read_csv('u.user', sep='|')

print("a. 5 dòng đầu:")
print(df.head())

# b. Tuổi trung bình mỗi nghề
avg_age_by_job = df.groupby('occupation')['age'].mean()
print("\nb. Tuổi trung bình theo nghề:")
print(avg_age_by_job)

# c. Tỷ lệ nam theo nghề
gender_count = df.groupby(['occupation','gender']).size().unstack().fillna(0)

male_ratio = gender_count['M'] / (gender_count['M'] + gender_count['F'])
male_ratio_sorted = male_ratio.sort_values(ascending=False)

print("\nc. Tỷ lệ nam theo nghề (giảm dần):")
print(male_ratio_sorted)

# d. Tuổi nhỏ nhất & lớn nhất
age_min_max = df.groupby('occupation')['age'].agg(['min','max'])
print("\nd. Tuổi nhỏ nhất & lớn nhất:")
print(age_min_max)

# e. Tuổi trung bình theo nghề – giới
avg_age_job_gender = df.groupby(['occupation','gender'])['age'].mean()
print("\ne. Tuổi trung bình theo nghề – giới:")
print(avg_age_job_gender)

# f. Tỷ lệ % nam – nữ
gender_percent = gender_count.div(gender_count.sum(axis=1), axis=0) * 100
print("\nf. Tỷ lệ % nam – nữ:")
print(gender_percent)
