class MonHoc:
    def __init__(self, ma_mon, ten_mon, so_tiet):
        self.ma_mon = ma_mon
        self.ten_mon = ten_mon
        self.so_tiet = so_tiet

    def __str__(self):
        return f'{self.ma_mon},{self.ten_mon},{self.so_tiet}'


class HocVien:
    def __init__(self, CCCD, Ho_ten, Nam_sinh):
        self.CCCD = CCCD
        self.Ho_ten = Ho_ten
        self.Nam_sinh = Nam_sinh
        self.danhsachmon = []

    def them_mon(self, mon):
        self.danhsachmon.append(mon)

    def __str__(self):
        mon_info = "; ".join([str(mon) for mon in self.danhsachmon])
        return f"{self.CCCD},{self.Ho_ten},{self.Nam_sinh},{mon_info}"
    def soluongmon(self):
        return len(self.danhsachmon)
class Qly:
    def __init__(self, file_name):
        self.file_name = file_name
        self.danhsachhocvien = []

    def Nhaphocvien(self):
        CCCD = input("Nhập CCCD: ")
        Ho_ten = input("Nhập họ tên học viên: ")
        Nam_sinh = input("Nhập năm sinh học viên: ")

        hoc_vien = HocVien(CCCD, Ho_ten, Nam_sinh)
        while True:
            ma_mon = input("Nhập mã môn (gõ 'stop' để dừng): ")
            if ma_mon.lower() == 'stop':
                break
            ten_mon = input("Nhập tên môn học: ")
            so_tiet = input("Nhập số tiết: ")

            mon = MonHoc(ma_mon, ten_mon, so_tiet)
            hoc_vien.them_mon(mon)

        self.danhsachhocvien.append(hoc_vien)

    def luu_du_lieu(self):
        with open(self.file_name, 'w') as file:
            for hoc_vien in self.danhsachhocvien:
                file.write(str(hoc_vien) + '\n')

    def hien_thi_danh_sach(self):
        if not self.danhsachhocvien:
            print("Danh sách học viên hiện tại trống!")
        else:
            for hoc_vien in self.danhsachhocvien:
                print(hoc_vien)
    def hienthihocvien2mon(self):
        print("\n Học viên đăng kí ít nhất 2 môn: ")
        for hv in self.danhsachhocvien:
            if hv.soluongmon()>=2:
                print(hv)
    def hienthimonhocnhieunhat(self):
        mon_count={}
        for hv in self.danhsachhocvien:
            for mon in hv.danhsachmon:
                if mon not in hv.danhsachmon:
                    mon_count[mon.ten_mon]=0
                mon_count[mon.ten_mon]+=1
        max_count=max(mon_count.values())
        print("Môn học được đăng ký nhiều nhất: ",max_count)

    def thong_ke_hoc_vien_tren_mon(self):
        mon_count = {}
        for hoc_vien in self.danhsachhocvien:
            for mon in hoc_vien.danhsachmon:
                if mon.ten_mon not in mon_count:
                    mon_count[mon.ten_mon] = 0
                mon_count[mon.ten_mon] += 1

        print("\nThống kê số lượng học viên đăng ký mỗi môn học:")
        for mon, count in mon_count.items():
            print(f"Môn: {mon}, Số học viên đăng ký: {count}")

def main():
    quan_ly = Qly("dssv.txt")
    while True:
        print("\nChương trình quản lý học viên")
        print("1. Nhập thông tin học viên")
        print("2. Lưu danh sách học viên vào tập tin")
        print("3. Hiển thị danh sách học viên")
        print("4. Hiển thị học viên đăng ký ít nhất hai môn học")
        print("5. Hiển thị môn học được nhiều sinh viên đăng ký nhất")
        print("6. Thống kê số lượng học viên trên mỗi môn học")
        print("7. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == '1':
            quan_ly.Nhaphocvien()
        elif choice == '2':
            quan_ly.luu_du_lieu()
            print("Danh sách học viên đã được lưu vào tập tin.")
        elif choice == '3':
            quan_ly.hien_thi_danh_sach()
        elif choice == '4':
            quan_ly.hien_thi_hoc_vien_2_mon()
        elif choice == '5':
            quan_ly.hien_thi_mons_hoc_nhieu_nhat()
        elif choice == '6':
            quan_ly.thong_ke_hoc_vien_tren_mon()
        elif choice == '7':
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")

if __name__ == "__main__":
    main()