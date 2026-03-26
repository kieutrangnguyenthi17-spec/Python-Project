from datetime import datetime


class GiaoDich:
    def __init__(self, ma_gd, ngay_gd, don_gia, so_luong):
        self.ma_gd = ma_gd
        self.ngay_gd = datetime.strptime(ngay_gd, "%d/%m/%Y")
        self.don_gia = don_gia
        self.so_luong = so_luong
        self.thanh_tien = self.tinh_thanh_tien()

    def tinh_thanh_tien(self):
        return self.so_luong * self.don_gia

    def __str__(self):
        return f"GD {self.ma_gd}: Ngày {self.ngay_gd.strftime('%d/%m/%Y')}, Đơn giá: {self.don_gia}, Số lượng: {self.so_luong}, Thành tiền: {self.thanh_tien}"


class GiaoDichVang(GiaoDich):
    def __init__(self, ma_gd, ngay_gd, don_gia, so_luong, loai_vang):
        super().__init__(ma_gd, ngay_gd, don_gia, so_luong)
        self.loai_vang = loai_vang  # 18k, 24k, 9999

    def __str__(self):
        return f"{super().__str__()}, Loại vàng: {self.loai_vang}"


class GiaoDichTienTe(GiaoDich):
    def __init__(self, ma_gd, ngay_gd, so_luong, ty_gia, loai_tien_te, loai_gd):
        # Loại giao dịch (mua/bán), loại tiền tệ (USD, EUR, AUD)
        super().__init__(ma_gd, ngay_gd, ty_gia, so_luong)
        self.loai_tien_te = loai_tien_te
        self.loai_gd = loai_gd  # 'mua' or 'bán'

    def tinh_thanh_tien(self):
        if self.loai_gd == 'mua':
            return self.so_luong * self.don_gia
        elif self.loai_gd == 'bán':
            return (self.so_luong * self.don_gia) * 1.05  # Đã tính thêm phí bán

    def __str__(self):
        return f"{super().__str__()}, Loại tiền tệ: {self.loai_tien_te}, Loại giao dịch: {self.loai_gd}"


# Danh sách giao dịch
class QuanLyGiaoDich:
    def __init__(self):
        self.danh_sach = []

    def them_giao_dich(self, giao_dich):
        self.danh_sach.append(giao_dich)

    def hien_thi_danh_sach(self):
        for gd in self.danh_sach:
            print(gd)

    def tinh_tong_so_luong_theo_loai(self):
        tong_so_luong_vang = 0
        tong_so_luong_tien_te = 0
        for gd in self.danh_sach:
            if isinstance(gd, GiaoDichVang):
                tong_so_luong_vang += gd.so_luong
            elif isinstance(gd, GiaoDichTienTe):
                tong_so_luong_tien_te += gd.so_luong
        print(f"Tổng số lượng giao dịch vàng: {tong_so_luong_vang}")
        print(f"Tổng số lượng giao dịch tiền tệ: {tong_so_luong_tien_te}")

    def tinh_tong_thanh_tien_theo_loai(self):
        tong_thanh_tien_vang = 0
        tong_thanh_tien_tien_te = 0
        for gd in self.danh_sach:
            if isinstance(gd, GiaoDichVang):
                tong_thanh_tien_vang += gd.thanh_tien
            elif isinstance(gd, GiaoDichTienTe):
                tong_thanh_tien_tien_te += gd.thanh_tien
        print(f"Tổng thành tiền giao dịch vàng: {tong_thanh_tien_vang}")
        print(f"Tổng thành tiền giao dịch tiền tệ: {tong_thanh_tien_tien_te}")


# Test
if __name__ == "__main__":
    quan_ly = QuanLyGiaoDich()

    # Thêm giao dịch vàng
    gd_vang_1 = GiaoDichVang("GD001", "09/12/2025", 450000, 10, "24k")
    gd_vang_2 = GiaoDichVang("GD002", "10/12/2025", 500000, 5, "18k")

    # Thêm giao dịch tiền tệ
    gd_tien_te_1 = GiaoDichTienTe("GD003", "09/12/2025", 1000, 23000, "USD", "mua")
    gd_tien_te_2 = GiaoDichTienTe("GD004", "09/12/2025", 500, 24000, "EUR", "bán")

    # Thêm vào danh sách
    quan_ly.them_giao_dich(gd_vang_1)
    quan_ly.them_giao_dich(gd_vang_2)
    quan_ly.them_giao_dich(gd_tien_te_1)
    quan_ly.them_giao_dich(gd_tien_te_2)

    # Hiển thị danh sách giao dịch
    quan_ly.hien_thi_danh_sach()

    # Tính tổng số lượng theo loại
    quan_ly.tinh_tong_so_luong_theo_loai()

    # Tính tổng thành tiền theo loại
    quan_ly.tinh_tong_thanh_tien_theo_loai()
