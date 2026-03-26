import numpy as np
sales = np.random.randint(10, 100, size=(2, 7))
days = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "CN"]
sessions = ["Sáng", "Chiều"]
print("Bảng bán hàng:")
print(sales)
#a
max_total = 0
best_day = 0

for j in range(7):
    total = sales[0][j] + sales[1][j]
    if total > max_total:
        max_total = total
        best_day = j

print(f"Ngày bán nhiều nhất: {days[best_day]} ({max_total} sản phẩm)")
#b
max_sale = sales[0][0]
best_session = 0
best_day = 0

for i in range(2):
    for j in range(7):
        if sales[i][j] > max_sale:
            max_sale = sales[i][j]
            best_session = i
            best_day = j

print(f"Bán nhiều nhất vào: {sessions[best_session]} - {days[best_day]} ({max_sale} sản phẩm)")
#c
morning_better = 0
afternoon_better = 0
for j in range(7):
    if sales[0][j] > sales[1][j]:
        morning_better += 1
    elif sales[0][j] < sales[1][j]:
        afternoon_better += 1
if morning_better > afternoon_better:
    print("Kết luận: Buổi SÁNG bán nhiều hơn")
elif morning_better < afternoon_better:
    print("Kết luận: Buổi CHIỀU bán nhiều hơn")
else:
    print("Kết luận: Hai buổi bán như nhau")