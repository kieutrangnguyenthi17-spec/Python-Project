#1-7
it_companies = {'Facebook', 'Google', 'Microsoft','Apple','IBM','Oracle','Amazon'}
A={19,22,24,20,25,26}
B={19,22,20,25,26,24,28,27}
age=[22,19,24,25,26,24,25,24]
#cau1
print("Độ dài: ",len(it_companies))
#cau2
it_companies.add('Twitter')
print("Thêm phần tử: ",it_companies)
#cau3
it_companies.update(['Tiktok','Shopee','Zalo'])
print(["Thêm 1 số phần tử: ",it_companies])
#cau4
it_companies.remove('Apple')
print("Xóa: ",it_companies)
#cau5
# it_companies.discard('Twitter')
# it_companies.remove('Twitter')
# print(it_companies)
# cau6
A.update(B)
print("Nối A vs B:",A)
#cau7
PTC=A&B
print("Phần tử chung: ",PTC)
