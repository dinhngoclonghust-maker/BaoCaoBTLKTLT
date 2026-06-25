# data_structures.py
class Node:
    """Mắt xích của Danh sách liên kết"""
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """Danh sách liên kết đơn tự cài đặt, thay thế cho List của Python"""
    def __init__(self):
        self.head = None
        self.tail = None
        self._length = 0

    def append(self, data):
        """Thêm phần tử vào cuối danh sách"""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._length += 1

    def remove_by_condition(self, condition_func):
        """Xóa phần tử dựa trên một điều kiện (hàm lambda)"""
        current = self.head
        prev = None
        while current is not None:
            if condition_func(current.data):
                if prev is None:  # Xóa ở đầu
                    self.head = current.next
                    if self.head is None: # Nếu danh sách chỉ có 1 phần tử
                        self.tail = None
                else:
                    prev.next = current.next
                    if current == self.tail: # Nếu xóa ở cuối
                        self.tail = prev
                self._length -= 1
                return True
            prev = current
            current = current.next
        return False

    def iterate(self):
        """Hàm sinh (generator) để duyệt danh sách bằng vòng lặp for dễ dàng"""
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def get_length(self):
        return self._length

    def clone(self):
        """Tạo bản sao của danh sách để phục vụ thuật toán sắp xếp không làm hỏng list gốc"""
        new_list = LinkedList()
        for item in self.iterate():
            new_list.append(item)
        return new_list