# Tính chu vi & diện tích các hình (abstract) - lớp cha. Viết chương trình tính chu vi và điện tích của một số hình như sau:
# a. Hình tròn
# b. Hình chữ nhật
# c. Hình tam giác
import math
class Hinh():
    def TinhCV(self):
        pass
    def TinhS(self):
        pass
class HinhTron(Hinh):
    def __init__(self, bankinh):
        self.bankinh = bankinh
    def TinhCV(self):
        return 2*math.pi*self.bankinh
    def TinhS(self):
        return math.pi*self.bankinh**2
class HinhChuNhat(Hinh):
    def __init__(self, chieudai, chieurong):
        self.chieudai = chieudai
        self.chieurong = chieurong
    def TinhCV(self):
        return (self.chieudai*self.chieurong)*2
    def TinhS(self):
        return (self.chieudai*self.chieurong)
class HinhTamGiac(Hinh):
    def __init__(self, canh1, canh2, canh3):
        self.canh1 = canh1
        self.canh2 = canh2
        self.canh3 = canh3
    def TinhCV(self):
        return self.canh1+self.canh2+self.canh3
    def TinhS(self):
        s = (self.canh1 + self.canh2 + self.canh3) / 2
        return math.sqrt(s * (s - self.canh1) * (s - self.canh2) * (s - self.canh3))
hinh_tron = HinhTron(5)
print(f"Hình tròn bán kính 5 - Chu vi: {hinh_tron.TinhCV():.2f}, Diện tích: {hinh_tron.TinhS():.2f}")
            
hinh_chu_nhat = HinhChuNhat(4, 7)
print(f"Hình chữ nhật 4x7 - Chu vi: {hinh_chu_nhat.TinhCV():.2f}, Diện tích: {hinh_chu_nhat.TinhS():.2f}")

hinh_tam_giac = HinhTamGiac(3, 4, 5)
print(f"Hình tam giác 3-4-5 - Chu vi: {hinh_tam_giac.TinhCV():.2f}, Diện tích: {hinh_tam_giac.TinhS():.2f}")