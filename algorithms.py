# algorithms.py
def linear_search_first(linked_list, condition_func):
    """Tìm kiếm tuần tự, trả về phần tử đầu tiên thỏa mãn điều kiện"""
    for item in linked_list.iterate():
        if condition_func(item):
            return item
    return None

def linear_search_all(linked_list, condition_func):
    """Tìm kiếm tuần tự, trả về LinkedList chứa TẤT CẢ phần tử thỏa mãn điều kiện"""
    from data_structures import LinkedList
    results = LinkedList()
    for item in linked_list.iterate():
        if condition_func(item):
            results.append(item)
    return results

def bubble_sort(linked_list, compare_func):
    """
    Sắp xếp nổi bọt trên LinkedList (Đổi data giữa các Node, không đổi con trỏ).
    compare_func(a, b) trả về True nếu cần hoán đổi a và b.
    """
    if linked_list.get_length() <= 1:
        return
    
    swapped = True
    while swapped:
        swapped = False
        current = linked_list.head
        while current is not None and current.next is not None:
            if compare_func(current.data, current.next.data):
                # Hoán đổi dữ liệu giữa 2 node
                current.data, current.next.data = current.next.data, current.data
                swapped = True
            current = current.next