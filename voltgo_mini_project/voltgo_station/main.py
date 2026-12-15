"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()

    def hien_lich():
        print("Lịch sạc: " + noi(lich.ds_lich))

    def xe_den():
        bien_so = input("Biển số: ")
        pin = input("Phần trăm pin: ")
        hang, bien_so = tram.xe_den(bien_so, pin)
        ten_hang = "ưu tiên" if hang == "uu_tien" else "thường"
        print(f"Đã xếp {bien_so} vào hàng {ten_hang}.")

    def goi_xe():
        bien_so = tram.goi_xe()
        if bien_so is None:
            print("Không có xe đang chờ.")
        else:
            print(f"Mời xe {bien_so} vào trụ sạc.")

    def xe_roi_hang():
        bien_so_text = input("Biển số: ")
        if tram.roi_hang(bien_so_text):
            print(f"Xe {chuan_hoa_bien_so(bien_so_text)} đã rời hàng chờ.")
        else:
            print("Lỗi: Không tìm thấy xe trong hàng chờ")

    def xem_hang_cho():
        so_uu_tien, so_thuong = tram.so_xe_cho()
        print(f"Ưu tiên ({so_uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
        print(f"Thường ({so_thuong}): {noi(tram.hang_thuong.to_list())}")
        print("Vừa gọi: " + noi(list(tram.gan_day)))

    def dat_lich():
        bien_so = chuan_hoa_bien_so(input("Biển số: "))
        lich.dat_lich(bien_so)
        print(f"Đã đặt lịch cho {bien_so}.")
        hien_lich()

    def huy_lich():
        bien_so = chuan_hoa_bien_so(input("Biển số: "))
        if lich.huy_lich(bien_so):
            print(f"Đã huỷ lịch của {bien_so}.")
        else:
            print("Lỗi: Không có lịch của xe này")
        hien_lich()

    def hoan_tac():
        bien_so = lich.hoan_tac()
        if bien_so is None:
            print("Không có thao tác để hoàn tác.")
        else:
            print(f"Đã hoàn tác thao tác của {bien_so}.")
        hien_lich()

    def lam_lai():
        bien_so = lich.lam_lai()
        if bien_so is None:
            print("Không có thao tác để làm lại.")
        else:
            print(f"Đã làm lại thao tác của {bien_so}.")
        hien_lich()

    def tinh_tien():
        kwh_text = input("Số kWh: ").strip()
        if not (kwh_text.isascii() and kwh_text.isdigit() and 1 <= int(kwh_text) <= 200):
            raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
        kwh = int(kwh_text)
        print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")

    def do_hieu_nang():
        print(" | ".join(["n", "list.pop(0) (ms)", "LinkedQueue (ms)", "deque (ms)"]))
        for dong in do_goi_het([20000, 40000, 80000]):
            print(" | ".join(str(so) for so in dong))

    while True:
        print(MENU)
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:  # hết dữ liệu nhập: thoát êm, không báo lỗi
            return
        try:
            if lua_chon == "0":
                print("Tạm biệt!")
                print()
                return
            elif lua_chon == "1":
                xe_den()
            elif lua_chon == "2":
                goi_xe()
            elif lua_chon == "3":
                xe_roi_hang()
            elif lua_chon == "4":
                xem_hang_cho()
            elif lua_chon == "5":
                dat_lich()
            elif lua_chon == "6":
                huy_lich()
            elif lua_chon == "7":
                hoan_tac()
            elif lua_chon == "8":
                lam_lai()
            elif lua_chon == "9":
                tinh_tien()
            elif lua_chon == "10":
                do_hieu_nang()
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except (ValueError, IndexError) as loi:
            print(f"Lỗi: {loi}")
        except EOFError:
            return
        print()


if __name__ == "__main__":
    main()
