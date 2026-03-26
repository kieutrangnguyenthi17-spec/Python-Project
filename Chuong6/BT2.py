import math
class TamGiac():
    def __init__(self, canh1, canh2, canh3, mausac):
        self.canh1 = canh1
        self.canh2 = canh2
        self.canh3 = canh3
        self.mausac = mausac
    def CV(self):
        return self.canh1+self.canh2+self.canh3
    def S(self):
        s=(self.canh1+self.canh2+self.canh3)/2
        return math.sqrt(s*(s-self.canh1)*(s-self.canh2)*(s-self.canh3))
    def infor(self):
        chuvi = self.CV()
        dientich = self.S()
        print("Thông tin tam giác:")
        print(f"Các cạnh: {self.canh1}, {self.canh2}, {self.canh3}")
        print(f"Màu sắc: {self.mausac}")
        print(f"Chu vi: {chuvi:.2f}")
        print(f"Diện tích: {dientich:.2f}")
    def loaitg(self):
        if(self.canh1 == self.canh2 and self.canh2 == self.canh3):
            print("Đây là tam giác đều!")
        elif (self.canh1)**2 + (self.canh2)**2==(self.canh3)**2:
            print("Đây là tam giác vuông!")
        elif self.canh1 == self.canh2 or self.canh1 == self.canh3 or self.canh2 == self.canh3:
            print("Đây là tam giác cân!")
        else: print("Đây là tam giác thường!")
tamgiac1 = TamGiac(3, 4, 5, "Đỏ")  # Tam giác vuông
tamgiac2 = TamGiac(5, 5, 5, "Xanh")  # Tam giác đều
tamgiac3 = TamGiac(3, 4, 6, "Vàng")  # Tam giác thường
tamgiac4 = TamGiac(5, 12, 13, "Xám")  # Tam giác vuông

# Hiển thị thông tin và loại tam giác
tamgiac1.infor()
tamgiac1.loaitg()