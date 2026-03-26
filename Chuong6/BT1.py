import math
class circle():
    def __init__(self,radius):
        self.radius=radius
    def C(self):
        return 2 * math.pi * self.radius
    def S(self):
        return math.pi * (self.radius**2)
    def infor(self):
        chuvi = self.C()
        dientich = self.S()
        print(f"Circle ìnformation:")
        print(f"Radius: {self.radius}")
        print(f"Chu Vi: {chuvi:.2f}")
        print(f"Dien Tich: {dientich:.2f}")
circle = circle(5)
circle.infor()

