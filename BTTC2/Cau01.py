while True:
    x = input("letter: ")
    gp = None
    if (x == 'A+') or (x == 'A'):
        gp = 4.0
    elif x == 'A-':
        gp = 3.7
    elif x == 'B+':
        gp = 3.3
    elif x == 'B':
        gp = 3.0
    elif x == 'B-':
        gp = 2.7
    elif x == 'C+':
        gp = 2.3
    elif x == 'C':
        gp = 2.0
    elif x == 'C-':
        gp = 1.7
    elif x == 'D+':
        gp = 1.3
    elif x == 'D':
        gp = 1.0

    if gp is not None:
        print("Điểm số tương ứng là:", gp)
        break
    else:
        print("Yêu cầu nhập lại. Ký tự không hợp lệ!")
