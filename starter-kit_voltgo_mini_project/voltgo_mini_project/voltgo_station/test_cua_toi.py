"""Bộ test của tôi cho FR-01 - FR-03 (LinkedQueue, LinkedStack, LichSac).

Quy ước (C-06): dùng assert; kiểm tra ngoại lệ bằng try/except, không dùng pytest.raises.
Mỗi test kiểm tra cả kết quả trả về lẫn trạng thái bên trong (head, tail, _size) vì lỗi ở
đầu, cuối, hàng rỗng hay phần tử duy nhất thường chỉ lộ ra ở các thuộc tính này.
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def bat_loi(ham, *tham_so):
    """Gọi ham(*tham_so); trả về (tên kiểu lỗi, thông báo) nếu có ngoại lệ, không thì None."""
    try:
        ham(*tham_so)
    except Exception as loi:
        return (type(loi).__name__, str(loi))
    return None


def tao_hang(*gia_tri):
    q = LinkedQueue()
    for g in gia_tri:
        q.enqueue(g)
    return q


def kiem_tra_hang(q, mong_doi):
    """Hàng phải có đúng nội dung mong_doi và head, tail, _size nhất quán."""
    assert q.to_list() == mong_doi
    assert q.size() == len(mong_doi)
    assert q._size == len(mong_doi)
    assert q.is_empty() == (len(mong_doi) == 0)
    if mong_doi:
        assert q.head.value == mong_doi[0]
        assert q.tail.value == mong_doi[-1]
        assert q.tail.next is None
    else:
        assert q.head is None and q.tail is None


# ---------- FR-01: LinkedQueue ----------
def test_queue_rong_dequeue_va_peek_bao_loi():
    q = LinkedQueue()
    kiem_tra_hang(q, [])
    assert bat_loi(q.dequeue) == ("IndexError", "hàng đợi rỗng")
    assert bat_loi(q.peek) == ("IndexError", "hàng đợi rỗng")
    kiem_tra_hang(q, [])  # lỗi không làm hỏng trạng thái


def test_queue_mot_phan_tu_enqueue_dequeue():
    q = LinkedQueue()
    q.enqueue("A")
    kiem_tra_hang(q, ["A"])
    assert q.head is q.tail
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    kiem_tra_hang(q, [])  # lấy phần tử cuối: head = tail = None, size 0


def test_queue_vao_truoc_ra_truoc_va_size():
    q = tao_hang("A", "B", "C", "D")
    kiem_tra_hang(q, ["A", "B", "C", "D"])
    assert [q.dequeue(), q.dequeue()] == ["A", "B"]
    kiem_tra_hang(q, ["C", "D"])
    q.enqueue("E")
    kiem_tra_hang(q, ["C", "D", "E"])


def test_queue_lay_het_roi_them_lai():
    q = tao_hang("A", "B")
    q.dequeue()
    q.dequeue()
    kiem_tra_hang(q, [])
    q.enqueue("C")  # tail phải nối đúng sau khi hàng đã từng rỗng
    q.enqueue("D")
    kiem_tra_hang(q, ["C", "D"])
    assert q.dequeue() == "C"
    assert q.dequeue() == "D"
    assert bat_loi(q.dequeue) == ("IndexError", "hàng đợi rỗng")
    q.enqueue("E")
    kiem_tra_hang(q, ["E"])


def test_queue_roi_hang_o_dau():
    q = tao_hang("A", "B", "C")
    assert q.roi_hang("A") is True
    kiem_tra_hang(q, ["B", "C"])
    assert q.head.value == "B"


def test_queue_roi_hang_o_giua():
    q = tao_hang("A", "B", "C", "D")
    assert q.roi_hang("B") is True
    kiem_tra_hang(q, ["A", "C", "D"])
    assert q.roi_hang("C") is True
    kiem_tra_hang(q, ["A", "D"])


def test_queue_roi_hang_o_cuoi_roi_them_tiep():
    q = tao_hang("A", "B", "C")
    assert q.roi_hang("C") is True
    kiem_tra_hang(q, ["A", "B"])
    assert q.tail.value == "B"
    q.enqueue("D")  # nếu tail không lùi thì D sẽ nối nhầm vào node đã bỏ
    kiem_tra_hang(q, ["A", "B", "D"])


def test_queue_roi_hang_phan_tu_duy_nhat():
    q = tao_hang("A")
    assert q.roi_hang("A") is True
    kiem_tra_hang(q, [])
    q.enqueue("B")
    kiem_tra_hang(q, ["B"])


def test_queue_roi_hang_khong_co_hoac_hang_rong():
    q = LinkedQueue()
    assert q.roi_hang("A") is False
    kiem_tra_hang(q, [])
    q = tao_hang("A", "B")
    assert q.roi_hang("Z") is False
    kiem_tra_hang(q, ["A", "B"])


def test_queue_roi_hang_chi_bo_node_dau_tien_trung_gia_tri():
    q = tao_hang("A", "B", "A", "C", "A")
    assert q.roi_hang("A") is True
    kiem_tra_hang(q, ["B", "A", "C", "A"])
    assert q.roi_hang("A") is True
    kiem_tra_hang(q, ["B", "C", "A"])
    assert q.roi_hang("A") is True  # lần này là node cuối
    kiem_tra_hang(q, ["B", "C"])
    assert q.roi_hang("A") is False


# ---------- FR-02: LinkedStack ----------
def test_stack_rong_pop_peek_bao_loi():
    s = LinkedStack()
    assert s.is_empty() is True and s.size() == 0
    assert bat_loi(s.pop) == ("IndexError", "ngăn xếp rỗng")
    assert bat_loi(s.peek) == ("IndexError", "ngăn xếp rỗng")
    assert s.size() == 0 and s.head is None


def test_stack_vao_sau_ra_truoc():
    s = LinkedStack()
    for x in [1, 2, 3]:
        s.push(x)
    assert s.size() == 3 and s._size == 3
    assert s.peek() == 3 and s.size() == 3  # peek không lấy ra
    assert [s.pop(), s.pop()] == [3, 2]
    assert s.size() == 1 and s.peek() == 1
    assert s.pop() == 1
    assert s.is_empty() is True and s.head is None and s.size() == 0


def test_stack_clear_roi_dung_lai():
    s = LinkedStack()
    for x in "abc":
        s.push(x)
    s.clear()
    assert s.is_empty() is True and s.size() == 0 and s.head is None
    assert bat_loi(s.pop) == ("IndexError", "ngăn xếp rỗng")
    s.clear()  # clear trên ngăn xếp rỗng không lỗi
    s.push("z")
    assert s.peek() == "z" and s.size() == 1
    assert s.pop() == "z" and s.is_empty() is True


# ---------- FR-03: LichSac ----------
def test_lich_dat_va_trung_bao_loi():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.ds_lich == ["A", "B"]
    assert bat_loi(lich.dat_lich, "A") == ("ValueError", "Xe đã có lịch sạc")
    assert lich.ds_lich == ["A", "B"]
    assert lich._lich_su.size() == 2  # đặt trùng không ghi thao tác nào
    assert lich.hoan_tac() == "B"
    assert lich.hoan_tac() == "A"
    assert lich.hoan_tac() is None


def test_lich_huy_ghi_dung_vi_tri_va_hoan_tac_ve_dung_cho():
    lich = LichSac()
    for bs in ["A", "B", "C", "D"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True          # giữa
    assert lich.huy_lich("A") is True          # đầu
    assert lich.huy_lich("D") is True          # cuối
    assert lich.ds_lich == ["C"]
    assert lich.huy_lich("Z") is False         # không có: không ghi gì
    assert lich._lich_su.size() == 7
    assert lich.hoan_tac() == "D" and lich.ds_lich == ["C", "D"]
    assert lich.hoan_tac() == "A" and lich.ds_lich == ["A", "C", "D"]
    assert lich.hoan_tac() == "B" and lich.ds_lich == ["A", "B", "C", "D"]


def test_lich_hoan_tac_dat_va_lam_lai_nhieu_buoc():
    lich = LichSac()
    assert lich.hoan_tac() is None and lich.lam_lai() is None   # chưa có gì
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.huy_lich("A")
    assert lich.ds_lich == ["B"]
    assert lich.hoan_tac() == "A" and lich.ds_lich == ["A", "B"]
    assert lich.hoan_tac() == "B" and lich.ds_lich == ["A"]
    assert lich.hoan_tac() == "A" and lich.ds_lich == []
    assert lich.hoan_tac() is None
    assert lich.lam_lai() == "A" and lich.ds_lich == ["A"]
    assert lich.lam_lai() == "B" and lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "A" and lich.ds_lich == ["B"]   # làm lại thao tác huỷ
    assert lich.lam_lai() is None


def test_lich_lam_lai_ghi_lai_vao_lich_su_de_hoan_tac_tiep():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["A"]
    assert lich.hoan_tac() == "A"   # thao tác được làm lại vẫn hoàn tác được
    assert lich.ds_lich == []


def test_lich_thao_tac_moi_sau_hoan_tac_mat_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.hoan_tac()                  # B chờ làm lại
    lich.dat_lich("C")               # thao tác mới
    assert lich.lam_lai() is None    # B không còn làm lại được
    assert lich.ds_lich == ["A", "C"]
    lich.hoan_tac()                  # C chờ làm lại
    assert lich.huy_lich("A") is True
    assert lich.lam_lai() is None    # huỷ thành công cũng làm mất làm lại
    lich.hoan_tac()                  # hoàn tác huỷ A
    assert lich.huy_lich("Z") is False   # huỷ thất bại KHÔNG làm mất làm lại
    assert lich.lam_lai() == "A"
