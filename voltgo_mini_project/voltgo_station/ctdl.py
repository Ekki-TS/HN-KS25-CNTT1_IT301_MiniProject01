"""Phần 1 (AI-0): thư viện cấu trúc dữ liệu tuyến tính của VoltGo.

LinkedQueue và LinkedStack lưu dữ liệu bằng các Node nối nhau; không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. List các giá trị từ đầu đến cuối hàng."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng, O(1)."""
        node = Node(value)
        if self.tail is None:      # hàng rỗng: node mới vừa là head vừa là tail
            self.head = node
        else:
            self.tail.next = node  # nối sau tail, không cần duyệt
        self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng, O(1). Rỗng báo IndexError("hàng đợi rỗng")."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        node = self.head
        self.head = node.next
        if self.head is None:      # vừa lấy phần tử cuối cùng: tail cũng phải về None
            self.tail = None
        self._size -= 1
        return node.value

    def size(self):
        """Số phần tử, O(1)."""
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value, trả True; không có thì trả False, hàng giữ nguyên."""
        truoc = None            # node đứng ngay trước node đang xét
        hien_tai = self.head
        while hien_tai is not None:
            if hien_tai.value == value:
                if truoc is None:
                    self.head = hien_tai.next      # bỏ node đầu: dời head
                else:
                    truoc.next = hien_tai.next     # bắc cầu qua node bị bỏ
                if hien_tai is self.tail:
                    self.tail = truoc              # bỏ node cuối: tail lùi (None nếu là node duy nhất)
                self._size -= 1
                return True
            truoc = hien_tai
            hien_tai = hien_tai.next
        return False


class LinkedStack:
    """Ngăn xếp: thêm và lấy ở đầu danh sách liên kết (head là đỉnh)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def push(self, value):
        """Đặt value lên đỉnh, O(1)."""
        self.head = Node(value, self.head)  # node mới trỏ tới đỉnh cũ rồi trở thành đỉnh
        self._size += 1

    def pop(self):
        """Lấy và trả về giá trị ở đỉnh, O(1). Rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        node = self.head
        self.head = node.next
        self._size -= 1
        return node.value

    def peek(self):
        """Giá trị ở đỉnh, không lấy ra. Rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def size(self):
        """Số phần tử, O(1)."""
        return self._size

    def clear(self):
        """Bỏ hết phần tử, O(1)."""
        self.head = None
        self._size = 0
