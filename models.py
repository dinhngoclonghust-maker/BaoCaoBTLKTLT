# models.py
class Book:
    def __init__(self, book_id, title, author, genre, total_qty, available_qty):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.total_qty = int(total_qty)
        self.available_qty = int(available_qty)
        self.status = "available" if self.available_qty > 0 else "unavailable"

    def update_status(self):
        self.status = "available" if self.available_qty > 0 else "unavailable"

    def to_dict(self):
        return {"book_id": self.book_id, "title": self.title, "author": self.author, 
                "genre": self.genre, "total_qty": self.total_qty, 
                "available_qty": self.available_qty, "status": self.status}

class Reader:
    def __init__(self, reader_id, name, reader_type):
        self.reader_id = reader_id
        self.name = name
        self.reader_type = reader_type # "sinh_vien" hoặc "giang_vien"
        self.max_borrow = 3 if reader_type == "sinh_vien" else 5

    def to_dict(self):
        return {"reader_id": self.reader_id, "name": self.name, 
                "reader_type": self.reader_type, "max_borrow": self.max_borrow}

class BorrowRecord:
    def __init__(self, record_id, reader_id, book_id, borrow_date, due_date, return_date=None, status="borrowing", fine=0):
        self.record_id = record_id
        self.reader_id = reader_id
        self.book_id = book_id
        self.borrow_date = borrow_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status
        self.fine = int(fine)

    def to_dict(self):
        return {"record_id": self.record_id, "reader_id": self.reader_id, "book_id": self.book_id,
                "borrow_date": self.borrow_date, "due_date": self.due_date,
                "return_date": self.return_date, "status": self.status, "fine": self.fine}