it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle',
'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]
#8
C=A.difference(B) #điểm chung
if not C: #điểm chung rỗng
    print("A là tập hợp con của B")
else: print("A không là tập hợp con của B")
#9
if A.isdisjoint(B):
    print("A và B là 2 tập hợp rời rạc")
else: print("A và B khoong là 2 tập hợp rời rạc")
#10
print("Nối: ", A|B)
print("Nối: ", B|A)
#11
D=A^B
print("Phần tử khác biệt đối xứng giữa A và B:",D)
#12
A.clear()
B.clear()
print(A)
print(B)
#13
my_age=set(age)
if(len(my_age)>len(age)):
    print("Tập hợp dài hơn!")
else: print("List dài hơn!")