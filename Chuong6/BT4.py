import math
class Diem():
    def __init__(self, x, y, mausac):
        self.x = x
        self.y = y
        self.mausac = mausac
    def describe(self):
        print(f"Tọa độ của điểm: ({self.x}, {self.y})")
        print(f"Màu sắc của điểm: {self.mausac}")
    def TinhTien(self, dx):
        return self.x +dx
    def TinhTienn(self,dx ,dy):
        return self.x + dx, self.y + dy
    def Khoangcachgoc(self):
        x2=0
        y2=0
        return math.sqrt((x2-self.x)**2+(y2-self.y)**2)
    def Khoangcach(self,d):
        return math.sqrt((self.x - d.x) ** 2 + (self.y - d.y) ** 2)

diem1 = Diem(3, 4, "Đỏ")
diem2 = Diem(7, 1, "Xanh")

# Hiển thị thông tin về điểm ban đầu
diem1.describe()
diem2.describe()

khoang_cach = diem1.Khoangcach(diem2)
print(f"Khoảng cách giữa hai điểm: {khoang_cach:.2f}")

# Tính khoảng cách của diem1 so với gốc tọa độ O(0, 0)
khoang_cach_goc = diem1.Khoangcachgoc()
print(f"Khoảng cách giữa diem1 và gốc tọa độ O(0, 0): {khoang_cach_goc:.2f}")