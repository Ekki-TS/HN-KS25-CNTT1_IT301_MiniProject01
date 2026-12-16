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


def nhap(prompt):
    """Đọc dữ liệu; trả None khi luồng nhập đã kết thúc."""
    try:
        return input(prompt)
    except EOFError:
        return None


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        raw_choice = nhap("Chọn chức năng (0-10): ")
        if raw_choice is None:
            print("Tạm biệt!")
            break
        try:
            choice = int(raw_choice)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            print()
            continue
        if choice < 0 or choice > 10:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            print()
            continue

        if choice == 0:
            print("Tạm biệt!")
            break
        elif choice == 1:
            bien_so = nhap("Nhập biển số: ")
            if bien_so is None:
                print("Tạm biệt!")
                break
            pin = nhap("Nhập mức pin (%): ")
            if pin is None:
                print("Tạm biệt!")
                break
            try:
                loai_hang, bien_so = tram.xe_den(bien_so, pin)
            except ValueError as loi:
                print(loi)
            else:
                ten_hang = "ưu tiên" if loai_hang == "uu_tien" else "thường"
                print(f"Đã xếp {bien_so} vào hàng {ten_hang}.")
        elif choice == 2:
            bien_so = tram.goi_xe()
            if bien_so is None:
                print("Không có xe trong hàng chờ.")
            else:
                print(f"Mời xe {bien_so} vào trụ sạc.")
        elif choice == 3:
            bien_so = nhap("Nhập biển số: ")
            if bien_so is None:
                print("Tạm biệt!")
                break
            try:
                da_roi_hang = tram.roi_hang(bien_so)
            except ValueError as loi:
                print(loi)
            else:
                if da_roi_hang:
                    print(f"Xe {bien_so.strip().upper()} đã rời hàng chờ.")
                else:
                    print(f"Không tìm thấy xe {bien_so.strip().upper()} trong hàng chờ.")
        elif choice == 4:
            uu_tien = tram.hang_uu_tien.to_list()
            thuong = tram.hang_thuong.to_list()
            print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
            print(f"Thường ({len(thuong)}): {noi(thuong)}")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif choice == 5:
            bien_so = nhap("Nhập biển số: ")
            if bien_so is None:
                print("Tạm biệt!")
                break
            try:
                bien_so = chuan_hoa_bien_so(bien_so)
                lich.dat_lich(bien_so)
            except ValueError as loi:
                print(loi)
            else:
                print(f"Đã đặt lịch cho {bien_so}.")
        elif choice == 6:
            bien_so = nhap("Nhập biển số: ")
            if bien_so is None:
                print("Tạm biệt!")
                break
            try:
                bien_so = chuan_hoa_bien_so(bien_so)
            except ValueError as loi:
                print(loi)
            else:
                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch cho {bien_so}.")
                else:
                    print(f"Không tìm thấy lịch của {bien_so}.")
        elif choice == 7:
            bien_so = lich.hoan_tac()
            if bien_so is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif choice == 8:
            bien_so = lich.lam_lai()
            if bien_so is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bien_so}.")
        elif choice == 9:
            raw_kwh = nhap("Nhập số kWh: ")
            if raw_kwh is None:
                print("Tạm biệt!")
                break
            try:
                kwh = int(raw_kwh)
                if kwh < 0 or kwh > 200:
                    raise ValueError("Số kWh phải là số nguyên từ 0 đến 200")
            except ValueError as loi:
                print(loi)
            else:
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
        elif choice == 10:
            for n, ms_list, ms_linked, ms_deque in do_goi_het([1000, 5000, 10000]):
                print(f"n={n}: list={ms_list} ms, LinkedQueue={ms_linked} ms, deque={ms_deque} ms")
        print()

if __name__ == "__main__":
    main()
