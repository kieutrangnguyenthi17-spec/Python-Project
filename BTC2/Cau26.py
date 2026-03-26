binary=input("Nhập số nhị phân:")
power =0
decimal=0
for digit in reversed(binary):   #digit-> duyệt từng kí tự/ reversed-> đảo ngược
    if digit == '1':
        decimal+=int(digit)*(2**power)
    power+=1
print("Decimail:",decimal)