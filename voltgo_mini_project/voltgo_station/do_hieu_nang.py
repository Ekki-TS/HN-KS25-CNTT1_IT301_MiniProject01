"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        # Dựng dữ liệu nằm NGOÀI phần tính giờ
        ds = list(range(n))
        hang = LinkedQueue()
        for x in range(n):
            hang.enqueue(x)
        dq = deque(range(n))

        def lay_het_list():
            for _ in range(n):
                ds.pop(0)      # dời n-1 phần tử mỗi lần: O(n) -> tổng O(n^2)

        def lay_het_linked():
            for _ in range(n):
                hang.dequeue()  # O(1) mỗi lần

        def lay_het_deque():
            for _ in range(n):
                dq.popleft()    # O(1) mỗi lần

        ms_list = timeit.timeit(lay_het_list, number=1) * 1000
        ms_linked = timeit.timeit(lay_het_linked, number=1) * 1000
        ms_deque = timeit.timeit(lay_het_deque, number=1) * 1000
        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))
    return ket_qua
