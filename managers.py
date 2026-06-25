# managers.py
import datetime
from models import Book, Reader, BorrowRecord
import algorithms as algorithms
import file_handler   as file_handler
class LibraryManager:
    def __init__(self):
        self.books = file_handler.load_books()
        self.readers = file_handler.load_readers()
        self.records = file_handler.load_records()

    def save_all(self):
        file_handler.save_to_json("books.json", self.books)
        file_handler.save_to_json("readers.json", self.readers)
        file_handler.save_to_json("borrow_records.json", self.records)

    # ================= QUẢN LÝ SÁCH =================
    def add_book(self, title, author, genre, total_qty):
        # Sinh mã tự động S001, S002...
        new_id_num = self.books.get_length() + 1
        book_id = f"S{new_id_num:03d}"
        new_book = Book(book_id, title, author, genre, total_qty, total_qty)
        self.books.append(new_book)
        self.save_all()
        print(f"[*] Đã thêm sách mới: {book_id}")

    def show_all_books(self):
        print(f"\n{'Mã Sách':<10} | {'Tên Sách':<25} | {'Tác giả':<20} | {'Tổng':<5} | {'Còn lại':<7} | {'Trạng thái'}")
        print("-" * 90)
        for b in self.books.iterate():
            print(f"{b.book_id:<10} | {b.title:<25} | {b.author:<20} | {b.total_qty:<5} | {b.available_qty:<7} | {b.status}")

    # ================= QUẢN LÝ BẠN ĐỌC =================
    def add_reader(self, reader_id, name, reader_type):
        if algorithms.linear_search_first(self.readers, lambda r: r.reader_id == reader_id):
            print("[!] Mã sinh viên/giảng viên đã tồn tại!")
            return
        self.readers.append(Reader(reader_id, name, reader_type))
        self.save_all()
        print("[*] Thêm bạn đọc thành công!")

    def show_all_readers(self):
        print(f"\n{'Mã BĐ':<15} | {'Tên Bạn Đọc':<25} | {'Loại':<15} | {'Hạn mức'}")
        print("-" * 70)
        for r in self.readers.iterate():
            print(f"{r.reader_id:<15} | {r.name:<25} | {r.reader_type:<15} | {r.max_borrow}")

    # ================= MƯỢN / TRẢ SÁCH =================
    def borrow_book(self, reader_id, book_id):
        # 1. Kiểm tra bạn đọc
        reader = algorithms.linear_search_first(self.readers, lambda r: r.reader_id == reader_id)
        if not reader:
            print("[!] Không tìm thấy bạn đọc!")
            return

        # 2. Kiểm tra sách
        book = algorithms.linear_search_first(self.books, lambda b: b.book_id == book_id)
        if not book or book.available_qty <= 0:
            print("[!] Sách không tồn tại hoặc đã hết!")
            return

        # 3. Kiểm tra nợ quá hạn
        today_str = datetime.date.today().strftime("%Y-%m-%d")
        has_overdue = algorithms.linear_search_first(
            self.records, 
            lambda rec: rec.reader_id == reader_id and rec.status == "borrowing" and rec.due_date < today_str
        )
        if has_overdue:
            print("[!] Bạn đọc đang có sách nợ quá hạn, không thể mượn thêm!")
            return

        # 4. Kiểm tra số lượng đang mượn (để so sánh hạn mức)
        current_borrowed = algorithms.linear_search_all(
            self.records, lambda rec: rec.reader_id == reader_id and rec.status == "borrowing"
        ).get_length()
        
        if current_borrowed >= reader.max_borrow:
            print(f"[!] Đã vượt quá hạn mức mượn sách ({reader.max_borrow} cuốn).")
            return

        # 5. Xử lý mượn
        book.available_qty -= 1
        book.update_status()
        
        borrow_days = 14 if reader.reader_type == "sinh_vien" else 30
        borrow_date = datetime.date.today()
        due_date = borrow_date + datetime.timedelta(days=borrow_days)
        
        record_id = f"PM{self.records.get_length() + 1:03d}"
        new_record = BorrowRecord(record_id, reader_id, book_id, str(borrow_date), str(due_date))
        self.records.append(new_record)
        
        self.save_all()
        print(f"[*] Mượn sách thành công! Mã phiếu: {record_id}. Hạn trả: {due_date}")

    def return_book(self, reader_id, book_id):
        # Tìm phiếu mượn đang active
        record = algorithms.linear_search_first(
            self.records, 
            lambda r: r.reader_id == reader_id and r.book_id == book_id and r.status == "borrowing"
        )
        
        if not record:
            print("[!] Không tìm thấy giao dịch mượn sách này!")
            return

        # Tính toán trả
        return_date = datetime.date.today()
        due_date_obj = datetime.datetime.strptime(record.due_date, "%Y-%m-%d").date()
        
        fine = 0
        overdue_days = (return_date - due_date_obj).days
        if overdue_days > 0:
            fine = overdue_days * 5000
            print(f"[!] Sách trả quá hạn {overdue_days} ngày. Tiền phạt: {fine} VND")
        
        record.return_date = str(return_date)
        record.status = "returned"
        record.fine = fine

        # Cộng lại sách
        book = algorithms.linear_search_first(self.books, lambda b: b.book_id == book_id)
        if book:
            book.available_qty += 1
            book.update_status()

        self.save_all()
        print("[*] Trả sách thành công!")

    # ================= BÁO CÁO =================
    def report_overdue(self):
        today = datetime.date.today().strftime("%Y-%m-%d")
        overdue_records = algorithms.linear_search_all(
            self.records, 
            lambda r: r.status == "borrowing" and r.due_date < today
        )
        print("\n--- DANH SÁCH QUÁ HẠN ---")
        for rec in overdue_records.iterate():
            print(f"Phiếu: {rec.record_id} | Bạn đọc: {rec.reader_id} | Sách: {rec.book_id} | Hẹn trả: {rec.due_date}")

    def report_top_5_books(self):
        # Tự tạo một cấu trúc lưu đếm số lượt mượn (Vì không dùng Dictionary)
        class BookCount:
            def __init__(self, book_id):
                self.book_id = book_id
                self.count = 0

        from data_structures import LinkedList
        count_list = LinkedList()

        for rec in self.records.iterate():
            node_count = algorithms.linear_search_first(count_list, lambda c: c.book_id == rec.book_id)
            if node_count:
                node_count.count += 1
            else:
                new_bc = BookCount(rec.book_id)
                new_bc.count = 1
                count_list.append(new_bc)

        # Áp dụng Bubble Sort tự chế để sắp xếp giảm dần theo count
        algorithms.bubble_sort(count_list, lambda a, b: a.count < b.count)

        print("\n--- TOP 5 SÁCH ĐƯỢC MƯỢN NHIỀU NHẤT ---")
        top = 0
        for bc in count_list.iterate():
            book = algorithms.linear_search_first(self.books, lambda b: b.book_id == bc.book_id)
            book_name = book.title if book else "Unknown"
            print(f"{top+1}. {book_name} (Mã: {bc.book_id}) - {bc.count} lượt mượn")
            top += 1
            if top == 5: break