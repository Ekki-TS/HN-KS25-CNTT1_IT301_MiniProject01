# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

Ghi chú: theo SRS, Phần 1 (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py`) là mức AI-0. Giảng viên đã cho phép dùng AI cho phần này nên bản làm này có dùng AI cho cả Phần 1 và Phần 2; việc dùng AI được ghi trung thực trong nhật ký này.

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Claude | (dán link chia sẻ cuộc trò chuyện của bạn) | Phần 1: `ctdl.py` (FR-01, FR-02), `lich_sac.py` (FR-03), `test_cua_toi.py` (FR-04). Phần 2: `tram_sac.py` (FR-05 – FR-07), `tien_sac.py` (FR-08), `do_hieu_nang.py` (FR-09), `main.py` (FR-10), `bo_phien_xong` và đánh giá `ai_*` (FR-11), nháp `PHAN_TICH.md` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[]` trả 0; phiên có kWh 1, 2, 3, 4, 5 trả 15 | Đúng với mọi dữ liệu thử, O(n), không sửa đầu vào |
| ai_bo_phien_xong | Sửa (viết lại thành `bo_phien_xong`) | Đầu vào `[A xong, B xong, C dang_sac, D xong, E cho]`: hàm AI trả `B, C, E` (sót B, kết quả đúng phải là `C, E`) và `ds_phien` bị đổi thành `B, C, E`; `bo_phien_xong` trả `C, E` và đầu vào giữ nguyên | Vừa duyệt vừa `remove` làm nhảy phần tử liền sau, sửa trực tiếp đầu vào và O(n²); bản sửa duyệt một lượt tạo list mới, O(n) |
| ai_dem_luot | Giữ (có ghi chú hiệu năng) | `["a","b","a","c","b","a"]` trả `[("a",3),("b",2),("c",1)]` đúng thứ tự xuất hiện đầu tiên; `[]` trả `[]` | Kết quả đúng; O(n·k) chấp nhận được với số phiên sạc trong một ngày của một trạm. Nếu dữ liệu lớn mới cần đổi cách đếm (vì C-03 không cho dùng `dict` để tra cứu nhanh) |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

**Chỗ AI viết chưa đủ.** Bản nháp đầu của `main()` dùng một `dict` ánh xạ phím menu `"1"` … `"10"` sang hàm xử lý để gọi nhanh. Khi đối chiếu với ràng buộc C-03 (không dùng `dict`, `set` làm công cụ tra cứu nhanh) thấy có nguy cơ bị tính là vi phạm, nên đã thay bằng chuỗi `if/elif` (10 nhánh, không ảnh hưởng hiệu năng).

**Các trường hợp biên đã dùng để kiểm chứng Phần 2** (đều chạy thật, kết quả đúng):

- `xe_den`: biển số sai định dạng; pin `-1`, `101`, `12.5`, rỗng, khoảng trắng, `1e1`, `+5`; pin `19`/`20` (biên ưu tiên), `0` và `100`; biển số viết thường và có khoảng trắng; xe trùng ở hàng ưu tiên và xe trùng ở hàng thường (kể cả khi pin khác lần trước).
- `goi_xe`: ví dụ của SRS (U1–U5, T1–T2 ra U1, U2, U3, T1, U4, U5, T2); đã gọi 3 xe ưu tiên liên tiếp nhưng hàng thường rỗng thì vẫn gọi tiếp xe ưu tiên, xe thường đến sau được gọi ngay; hai hàng rỗng trả `None`; `gan_day` chỉ giữ 5 xe gần nhất.
- `roi_hang`: bỏ ở hàng ưu tiên, bỏ ở hàng thường, biển số không có trong hàng, biển số sai định dạng (báo lỗi), biển số viết thường.
- `tien_sac`: 0, 10, 11, 30, 31, 35 kWh với bảng mặc định; bảng một bậc `[(None, 1000)]`; bảng bốn bậc; kWh nhỏ hơn bậc đầu; bảng mặc định không bị sửa sau khi gọi; mã nguồn không chứa `for`, `while`, `sum`, `map`, `reduce`.
- `main.py`: phím trống, chữ, số âm, `11`; kWh `0`, `201`, `abc`, `-5`, `1`, `200`; biển số sai ở chức năng 1, 3, 5, 6; đặt lịch trùng; huỷ lịch không có; hoàn tác và làm lại khi không có thao tác; hết dữ liệu nhập giữa chừng (EOF) không báo lỗi Python.
- `bo_phien_xong`: danh sách rỗng, nhiều phiên "xong" liền nhau, đầu vào không bị sửa.

**Kiểm chứng Phần 1 và bộ test FR-04.**

- Bộ `test_cua_toi.py` có 18 hàm test (FR-01: 10, FR-02: 3, FR-03: 5), kiểm tra cả `head`, `tail`, `_size` sau mỗi thao tác. Chạy `python -m pytest -q` cùng bộ test công khai: 27 test xanh.
- Để kiểm tra bộ test có phát hiện được mã sai không, đã tạo 31 bản mã cố ý cài sai (thử từng lỗi một) và chạy `test_cua_toi.py` trên từng bản: 30 bản bị phát hiện, chỉ 1 bản sống sót và bản đó tương đương về hành vi (kiểm tra `head is None` thay cho `tail is None` ở `enqueue`, hai điều kiện luôn trùng nhau). Các lỗi đã thử: quên cập nhật `tail` khi `dequeue` hết hàng hoặc `roi_hang` ở cuối, quên `head` khi `roi_hang` ở đầu, quên `_size` ở `enqueue`/`dequeue`/`roi_hang`/`pop`/`clear`, `roi_hang` trả sai khi không tìm thấy, sai thông báo ngoại lệ, `peek` làm mất phần tử, đặt trùng không báo lỗi, ghi sai `vi_tri`, hoàn tác huỷ chèn sai chỗ, thao tác mới không xoá `_lam_lai`, huỷ thất bại lại xoá `_lam_lai`, `lam_lai` không ghi lại vào `_lich_su` hoặc xoá hết `_lam_lai`.
- Một bản cài sai dùng `continue` không dịch con trỏ trong `roi_hang` làm vòng lặp treo; bộ test phát hiện bằng cách chạy quá thời gian chờ.
