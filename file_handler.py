# file_handler.py
import json
import os
from data_structures import LinkedList
from models import Book, Reader, BorrowRecord

def save_to_json(filename, linked_list):
    """Chuyển LinkedList thành Python list tạm thời CHỈ ĐỂ ghi file JSON"""
    data = []
    for item in linked_list.iterate():
        data.append(item.to_dict())
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_books():
    books_list = LinkedList()
    if os.path.exists("books.json"):
        with open("books.json", 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                for item in data:
                    books_list.append(Book(item['book_id'], item['title'], item['author'], 
                                           item['genre'], item['total_qty'], item['available_qty']))
            except json.JSONDecodeError:
                print("[!] Lỗi đọc file books.json, có thể do file bị hỏng hoặc không đúng định dạng.")
    return books_list

def load_readers():
    readers_list = LinkedList()
    if os.path.exists("readers.json"):
        with open("readers.json", 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                for item in data:
                    readers_list.append(Reader(item['reader_id'], item['name'], item['reader_type']))
            except json.JSONDecodeError:
                print("[!] Lỗi đọc file readers.json, có thể do file bị hỏng hoặc không đúng định dạng.")
    return readers_list

def load_records():
    records_list = LinkedList()
    if os.path.exists("borrow_records.json"):
        with open("borrow_records.json", 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                for item in data:
                    records_list.append(BorrowRecord(item['record_id'], item['reader_id'], item['book_id'],
                                                     item['borrow_date'], item['due_date'], item['return_date'],
                                                     item['status'], item['fine']))
            except json.JSONDecodeError:
                pass
    return records_list