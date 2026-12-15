# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (điền)
- **Lớp:** (điền)
- **Link repository:** (điền, dạng `[Tên Lớp]_IT301_MiniProject01`)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** (điền theo máy của bạn, ví dụ: Intel Core i5-xxxx, Windows 11, Python 3.12)

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue`: hàng ưu tiên (pin < 20%) và hàng thường | `enqueue` O(1), `dequeue` O(1); kiểm tra xe trùng khi `xe_den` duyệt hai hàng O(n) | Xe đến trước phục vụ trước trong từng nhóm (FIFO); có `head` và `tail` nên thêm cuối và lấy đầu đều không phải duyệt | `list` + `pop(0)`: mỗi lần lấy dời n − 1 phần tử, O(n). Một hàng duy nhất sắp theo pin: chèn đúng chỗ tốn O(n) và xe pin cao không bao giờ tới lượt. `dict`/`set` để tra trùng: bị cấm bởi C-03 |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai hàng trên cộng một biến đếm `_lien_tiep` | `goi_xe` O(1): một phép so sánh bộ đếm rồi một `dequeue` | Chỉ cần nhớ đã gọi mấy xe ưu tiên liên tiếp, đủ 3 và hàng thường có xe thì nhường một xe thường rồi đếm lại từ 0; không phải duyệt hàng | Ưu tiên tuyệt đối: xe thường bị bỏ quên khi giờ cao điểm (đúng vấn đề nêu ở mục 2.1 của SRS). Xen kẽ 1 – 1: xe pin yếu chờ quá lâu |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` trên danh sách liên kết đơn, tìm ở hàng ưu tiên trước rồi hàng thường | O(n): duyệt tìm node đầu tiên có giá trị, giữ con trỏ node đứng trước để gỡ O(1) | Xe rời hàng ở vị trí bất kỳ nên phải tìm; giữ node đứng trước thì gỡ node không cần duyệt lại; riêng gỡ node đầu/cuối phải cập nhật `head`/`tail` | Danh sách liên kết đôi: tốn thêm một con trỏ mỗi node mà chỉ để tăng tốc thao tác hiếm. `list.remove`: vẫn O(n) và còn phải dời phần tử |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` `ds_lich` cho thứ tự lượt, cộng hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`, `pop` O(1); `huy_lich` và hoàn tác thao tác huỷ O(n) vì tìm hoặc chèn lại vào vị trí `vi_tri` | Hoàn tác luôn lấy thao tác gần nhất trước: đúng thứ tự vào sau ra trước. Mỗi thao tác chỉ ghi dữ liệu nhỏ (`"dat"`/`"huy"`, biển số, vị trí) | Lưu bản sao toàn bộ `ds_lich` sau mỗi thao tác: tốn O(n) thời gian và bộ nhớ cho mỗi thao tác. Dùng hàng đợi: FIFO sẽ hoàn tác thao tác cũ nhất, sai |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1), tự bỏ xe cũ nhất khi đầy | Cần đúng 5 phần tử gần nhất, thêm cuối và bỏ đầu đều O(1) mà không phải tự viết đoạn bỏ phần tử cũ | `list` + `pop(0)` hoặc cắt `[-5:]`: phải dời hoặc sao chép phần tử mỗi lần. `LinkedQueue`: phải tự kiểm tra giới hạn 5 và không cần duyệt giữa chừng nên không có lợi thêm |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc `[(số kWh, đơn giá), ..., (None, đơn giá)]` | O(b) với b là số bậc (mỗi lần gọi đệ quy bỏ một bậc) | Mỗi bước tính phần kWh thuộc bậc đầu rồi tính đệ quy phần còn lại trên các bậc sau; đúng với mọi bảng giá | Vòng lặp, `sum`, `map`, `reduce`: bị cấm ở FR-08. Công thức cứng ba bậc: sai khi đổi bảng giá |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Có `tail` nên nối node mới sau `tail`, không duyệt |
| LinkedQueue.dequeue | O(1) | Chỉ dời `head` sang node kế tiếp (và đặt `tail = None` khi lấy node cuối) |
| LinkedQueue.roi_hang | O(n) | Phải duyệt từ `head` tìm node đầu tiên có giá trị; xấu nhất là node cuối hoặc không có |
| LichSac.huy_lich | O(n) | Tìm biển số trong `ds_lich` và dồn các phần tử phía sau |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Phải chèn lại biển số vào đúng `vi_tri`, dời các phần tử phía sau; riêng `pop` ngăn xếp là O(1) |
| TramSac.xe_den | O(n) | Kiểm tra xe đã có ở hai hàng bằng cách duyệt (`to_list`); phần `enqueue` chỉ O(1) |
| TramSac.goi_xe | O(1) | Chỉ so sánh bộ đếm và gọi một `dequeue`, không duyệt hàng |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

> Số đo dưới đây lấy từ môi trường Linux x86_64 (Intel Xeon 2.3 GHz, 2 nhân), Python 3.13.18. **Hãy chạy lại `python main.py`, chọn 10 trên máy của bạn rồi thay bảng và dòng "Máy đo" ở đầu file** (số tuyệt đối mỗi máy mỗi khác, tỉ lệ khi n gấp đôi thì giống nhau).

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 27.0 | 1.5 | 0.4
40000 | 114.6 | 3.6 | 0.9
80000 | 463.6 | 7.0 | 1.7
```

| n gấp đôi | list.pop(0) | LinkedQueue | deque |
|---|---|---|---|
| 20.000 → 40.000 | x4,2 | x2,4 | x2,3 |
| 40.000 → 80.000 | x4,0 | x1,9 | x1,9 |

Nhận xét: khi n gấp đôi, thời gian của `list.pop(0)` tăng khoảng 4 lần vì mỗi lần lấy phải dời n − 1 phần tử sang trái, nên lấy hết n phần tử là O(n²). `LinkedQueue.dequeue` và `deque.popleft` chỉ tăng khoảng 2 lần vì mỗi lần lấy là O(1) (chỉ dời `head`), lấy hết n phần tử là O(n). Ở n = 80.000, `LinkedQueue` nhanh hơn `pop(0)` khoảng 66 lần và khoảng cách còn tăng khi n lớn. `deque` nhanh hơn `LinkedQueue` khoảng 4 lần vì được cài bằng C, trong khi `LinkedQueue` là mã Python tự cài. Kết luận: VoltGo nên dùng cấu trúc có lấy đầu O(1) (`LinkedQueue` tự cài vì đề yêu cầu thư viện tự cài, hoặc `deque` trong sản phẩm thật), không dùng `list.pop(0)`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Cộng `kwh` của mọi phiên bằng một vòng duyệt; danh sách rỗng trả 0. Không sửa đầu vào |
| ai_bo_phien_xong | **Sai** | O(n²) | (1) Vừa duyệt vừa `remove` nên các phần tử dồn lên và vòng lặp nhảy qua phần tử liền sau: `[A xong, B xong, C dang_sac, D xong, E cho]` trả về `B, C, E` (B vẫn là phiên "xong" mà còn sót). (2) Sửa trực tiếp `ds_phien` và trả về chính nó, trái yêu cầu "không làm thay đổi ds_phien". (3) Mỗi `remove` tìm lại từ đầu và dồn phần sau nên O(n) mỗi lần |
| ai_dem_luot | Đúng kết quả, chậm | O(n·k) với k là số biển số khác nhau, xấu nhất O(n²) | Mỗi biển số lại dựng list biển số đã gặp (O(k)) rồi `count` toàn bộ danh sách (O(n)) cho biển số mới. Kết quả đúng thứ tự xuất hiện đầu tiên, danh sách rỗng trả `[]`; không dùng `dict` nên phù hợp C-03, nhưng sẽ chậm khi dữ liệu lớn |

Bản sửa `bo_phien_xong`: duyệt một lượt và `append` các phiên có `trang_thai != "xong"` vào list mới. Kết quả giữ thứ tự, không sửa đầu vào, O(n) thời gian, O(n) bộ nhớ cho list kết quả.
