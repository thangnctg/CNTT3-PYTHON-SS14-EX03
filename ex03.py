def validate_score(score_input):
    score_input = score_input.strip()
    clean_input = score_input.replace('.', '', 1)
    if clean_input.isdigit() and score_input.count('.') <= 1:
        score = float(score_input)
        return 0 <= score <= 10
    return False

def find_student_by_id(student_list, student_id):
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    if average_score >= 6.5:
        return "Khá"
    if average_score >= 5.0:
        return "Trung bình"
    return "Yếu"

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for i, student in enumerate(student_list, 1):
        print(f"{i}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if not student_id:
            print("Mã học viên không được để trống!")
            continue
        if find_student_by_id(student_list, student_id):
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            continue
        break

    while True:
        name = input("Nhập tên học viên: ").strip()
        if not name:
            print("Tên học viên không được để trống!")
            continue
        name = name.title()
        break

    while True:
        math_input = input("Nhập điểm Toán: ").strip()
        if validate_score(math_input):
            math_score = float(math_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_input = input("Nhập điểm Anh: ").strip()
        if validate_score(english_input):
            english_score = float(english_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    student_list.append({
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    })
    print("Thêm học viên thành công!")

def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    student = find_student_by_id(student_list, student_id)
    
    if not student:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    while True:
        math_input = input("Nhập điểm Toán mới: ").strip()
        if validate_score(math_input):
            student["math_score"] = float(math_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_input = input("Nhập điểm Anh mới: ").strip()
        if validate_score(english_input):
            student["english_score"] = float(english_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    print("Cập nhật điểm thành công!")

def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for student in student_list:
        avg_score = (student["math_score"] + student["english_score"]) / 2
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg_score:.2f} | Xếp loại: {get_rank(avg_score)}")

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    
    choice = input("Lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        update_score(students)
    elif choice == "4":
        evaluate_students(students)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")