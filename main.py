# main.py
from managers import    LibraryManager

def print_menu():
    print("\n" + "="*30)
    print("=== QUẢN LÝ THƯ VIỆN ===")
    print("1. Quản lý Sách")
    print("2. Quản lý Bạn đọc")
    print("3. Mượn / Trả sách")
    print("4. Báo cáo")
    print("0. Thoát")
    print("="*30)

def main():
    manager = LibraryManager()

    # Tự động nạp dữ liệu mẫu nếu hệ thống chưa có sách (chạy lần đầu)
    if manager.books.get_length() == 0:
        manager.add_book("Kỹ thuật lập trình", "Nguyễn Văn A", "Giáo trình", 10)
        manager.add_book("Cấu trúc dữ liệu", "Trần Văn B", "Giáo trình", 5)
        manager.add_reader("20260001", "Hoàng Văn C", "sinh_vien")
        manager.add_reader("GV001", "TS. Lê D", "giang_vien")

    while True:
        print_menu()
        choice = input("Chọn chức năng (0-4): ")

        try:
            if choice == '1':
                print("\n--- Menu Sách ---")
                print("1. Thêm sách | 2. Hiển thị tất cả")
                sub = input("Chọn: ")
                if sub == '1':
                    t = input("Tên sách: ")
                    a = input("Tác giả: ")
                    g = input("Thể loại: ")
                    q = int(input("Số lượng: "))
                    manager.add_book(t, a, g, q)
                elif sub == '2':
                    manager.show_all_books()

            elif choice == '2':
                print("\n--- Menu Bạn đọc ---")
                print("1. Thêm bạn đọc | 2. Hiển thị tất cả")
                sub = input("Chọn: ")
                if sub == '1':
                    mid = input("Mã SV/GV: ")
                    name = input("Tên: ")
                    loai = input("Loại (sinh_vien / giang_vien): ")
                    manager.add_reader(mid, name, loai)
                elif sub == '2':
                    manager.show_all_readers()

            elif choice == '3':
                print("\n--- Menu Mượn/Trả ---")
                print("1. Mượn sách | 2. Trả sách")
                sub = input("Chọn: ")
                if sub == '1':
                    rid = input("Nhập mã sinh viên/giảng viên: ")
                    bid = input("Nhập mã sách: ")
                    manager.borrow_book(rid, bid)
                elif sub == '2':
                    rid = input("Nhập mã sinh viên/giảng viên: ")
                    bid = input("Nhập mã sách: ")
                    manager.return_book(rid, bid)

            elif choice == '4':
                print("\n--- Báo cáo ---")
                print("1. Sách quá hạn | 2. Top 5 sách mượn nhiều")
                sub = input("Chọn: ")
                if sub == '1':
                    manager.report_overdue()
                elif sub == '2':
                    manager.report_top_5_books()

            elif choice == '0':
                print("Đang lưu dữ liệu... Thoát chương trình.")
                manager.save_all()
                break
            else:
                print("[!] Lựa chọn không hợp lệ.")
        except Exception as e:
            print(f"[!] Đã xảy ra lỗi nhập liệu: {e}")

if __name__ == "__main__":
    main()