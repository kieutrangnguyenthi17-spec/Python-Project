# Viết hàm nhận vào hai tham số: một list chứa tốc độ quay của một động cơ nào đó (list số nguyên), và một giá
# trị min. Hàm trả về list các tốc độ quay nhỏ hơn min và indices của các tốc độ này
import math
def nhap_list_TocDo():
    TocDo = []
    while True:
        s = input("Nhập tốc độ (hoặc nhập ký tự khác để dừng): ")
        if s.isdigit():
            TocDo.append(int(s))
        else:
            break
    return TocDo
def Tocdoquay(TocDo,Min_value):
    values=[]
    indices=[]
    for i,v in enumerate(TocDo):
        if v<Min_value:
            values.append(v)
            indices.append(i)
    return values,indices
def main():
    Min_value = int(input("Min value: "))
    TD=nhap_list_TocDo()
    value, indice = Tocdoquay(TD,Min_value)
    print("Các tốc độ < min:", value)
    print("Vị trí tương ứng:", indice)
main()

