import math
values=[math.pi,math.pi/2,(4/3)*math.pi]
kq=False
for x in values:
    kt=math.sin(x)**2+math.cos(x)**2
    if(kt==1):
        kq=True
        print(kq)
