import math

class ToanHoc:
    def __init__(self, *nso):
        self.nso = nso

    def TinhTong(self):
        return sum(self.nso)

    def TinhTrungBinh(self):

        return sum(self.nso) / len(self.nso) if len(self.nso) > 0 else 0

    def TimMax(self):
        return max(self.nso)

    def TimMin(self):
        return min(self.nso)

    def HienThi(self):
        print("Dữ liệu số: ")
        print(f"Tổng: {self.TinhTong()}")
        print(f"Trung bình: {self.TinhTrungBinh()}")
        print(f"Max: {self.TimMax()}")
        print(f"Min: {self.TimMin()}")

toanhoc = ToanHoc(10, 20, 30, 40, 50)

toanhoc.HienThi()
