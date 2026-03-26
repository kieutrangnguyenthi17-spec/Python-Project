# 3. Viết chương trình quản lý thời gian trong ngày sử dụng dictionary với keys là các loại hoạt động (học, ngủ, thể
# dục, chơi, di chuyển...) và values là thời gian (theo phút) hoạt động tương ứng. Cần thực hiện chức năng:
# a. Nhập thêm thời gian: Hỏi người dùng nhập key hoạt động và số phút rồi cộng dồn vào số phút đang có.
# b. Thống kê thời gian các hoạt động (tính theo giờ), ví dụ: Học 8.4 giờ, Ngủ 7.2 giờ, Di chuyển 0.8 giờ...
# c. Cho biết 2 hoạt động được làm nhiều nhất và 2 hoạt động làm ít nhất trong ngày.
import math
keys=['học', 'ngủ', 'ăn','thể thao','chơi']
values=[180,600,150,150,200]
TT=dict(zip(keys,values))
print(TT)
#a
ak=input("Nhập hoạt động cần thêm: ")
av=int(input("Nhập thời gian cần thêm: "))
if ak in TT:
    TT[ak] += av
else:
    TT[ak] = av
print("Sau khi thêm thời gian: ", TT)
#b
sogio=(v/60 for v in values)
TG=dict(zip(keys,sogio))
print("Tính theo giờ:")
print(TG)
#c
maxt=max(TT.items(),key=lambda x: x[1])
print("Hoạt động làm nhiều nhất:", maxt)
mint=min(TT.items(),key=lambda x: x[1])
print("Hoạt động làm ít nhất:", mint)



