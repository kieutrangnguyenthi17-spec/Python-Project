def thap_ha_noi(n, a, b, c):
    if n == 1:
        print(f"Chuyển đĩa 1 từ {a} sang {c}")
    else:
        thap_ha_noi(n-1, a, c, b)          # Bước 1: chuyển n-1 đĩa sang cọc phụ
        print(f"Chuyển đĩa {n} từ {a} sang {c}")  # Bước 2: chuyển đĩa lớn nhất sang cọc đích
        thap_ha_noi(n-1, b, a, c)          # Bước 3: chuyển n-1 đĩa từ cọc phụ sang đích

# Nhập số đĩa
n = int(input("Nhập số lượng đĩa: "))
thap_ha_noi(n, 'A', 'B', 'C')