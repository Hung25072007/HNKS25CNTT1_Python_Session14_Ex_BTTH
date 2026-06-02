grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
    print("-" * 65)

    for student in book:
        math = student["info"][0]
        english = student["info"][1]
        avg = (math + english) / 2

        print(
            f"{student['id']:<6} | "
            f"{student['name']:<18} | "
            f"{math:<9} | "
            f"{english:<8} | "
            f"{avg:.2f}"
        )
    print("-" * 65)

def add_student(book):
    while True:
        new_id = input("Nhập mã học sinh mới: ")

        exist = False

        for student in book:
            if student["id"] == new_id:
                exist = True
                break

        if exist:
            print(f"Lỗi: Mã học sinh {new_id} đã tồn tại!")
        else:
            break

    name = input("Nhập tên học sinh: ")
    math = float(input("Nhập điểm Toán: "))
    english = float(input("Nhập điểm Anh: "))

    book.append({
        "id": new_id,
        "name": name,
        "info": (math, english)
    })

    print(f"Thành công: Đã thêm học sinh {new_id} vào hệ thống!")

def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ")

    for student in book:
        if student["id"] == student_id:

            math = float(input("Nhập điểm Toán mới: "))
            english = float(input("Nhập điểm Anh mới: "))

            student["info"] = (math, english)

            print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
            return

    print("Không tìm thấy học sinh!")

def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ")

    for student in book:
        if student["id"] == student_id:
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return

    print("Không tìm thấy học sinh!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_grades(grade_book)

        elif choice == "2":
            add_student(grade_book)

        elif choice == "3":
            update_scores(grade_book)

        elif choice == "4":
            delete_student(grade_book)

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ!")

main()
