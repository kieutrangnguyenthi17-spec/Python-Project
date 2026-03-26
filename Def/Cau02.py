#Viết hàm tên TinhTongChan có chức năng nhận vào hai số nguyên a, b và trả về trng bình cộng các số chẵn từ a
#đến b (việc kiểm tra chẵn bằng cách gọi hàm KiemTra thực hiện)
def TinhTongChan(a,b):
    sum=0
    for i in range(a,b+1):
        if(i%2==0):
            sum+=i
    return sum/(b-a+1)
a=int(input())
b=int(input())
print(TinhTongChan(a,b))