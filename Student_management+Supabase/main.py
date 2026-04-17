# main.py
import student_service

def show_menu():
    print("\n" + "="*45)
    print("   ỨNG DỤNG QUẢN LÝ SINH VIÊN (PostgreSQL)")
    print("="*45)
    print("1. Xem toàn bộ danh sách sinh viên")
    print("2. Tìm kiếm sinh viên theo tên")
    print("3. Thêm sinh viên mới")
    print("4. Cập nhật thông tin sinh viên")
    print("5. Xóa sinh viên")
    print("0. Thoát chương trình")
    print("="*45)

def main():
    while True:
        show_menu()
        choice = input("Vui lòng chọn chức năng (0-5): ")

        if choice == '1':
            print("\n--- DANH SÁCH SINH VIÊN ---")
            students = student_service.get_all_students()
            if students:
                for s in students:
                    # In thêm ID để người dùng có thể copy và dùng cho chức năng Sửa/Xóa
                    print(f"ID: {s['id']} | [{s['code']}] {s['fullname']} - GPA: {s['gpa']} - Ngành: {s['major']}")
            else:
                print("Danh sách trống. Hãy thêm sinh viên mới!")

        elif choice == '2':
            name = input("\nNhập tên sinh viên cần tìm: ")
            results = student_service.search_students_by_name(name)
            if results:
                print(f"\n--- TÌM THẤY {len(results)} KẾT QUẢ ---")
                for s in results:
                     print(f"ID: {s['id']} | [{s['code']}] {s['fullname']} - GPA: {s['gpa']}")
            else:
                print("Không tìm thấy sinh viên nào phù hợp.")

        elif choice == '3':
            print("\n--- THÊM SINH VIÊN MỚI ---")
            code = input("Nhập mã SV (Ví dụ: SV001): ")
            fullname = input("Nhập họ và tên: ")
            
            # Xử lý lỗi nếu người dùng nhập chữ thay vì số cho điểm GPA
            try:
                gpa = float(input("Nhập điểm GPA (Ví dụ: 3.5): "))
            except ValueError:
                print("=> Lỗi: Điểm GPA phải là một con số. Đã hủy thao tác thêm.")
                continue # Bỏ qua các bước dưới, quay lại menu chính

            major = input("Nhập chuyên ngành: ")
            
            new_student = student_service.create_student(code, fullname, gpa, major)
            if new_student:
                print("=> Thêm sinh viên thành công!")
            else:
                print("=> Thêm thất bại. Vui lòng kiểm tra lại (có thể Mã SV đã bị trùng).")

        elif choice == '4':
            print("\n--- CẬP NHẬT THÔNG TIN SINH VIÊN ---")
            student_id = input("Nhập ID của sinh viên cần sửa (Copy dòng ID khi xem danh sách): ")
            print("Nhập thông tin mới. (Lưu ý: Nhấn Enter để bỏ qua nếu không muốn sửa trường đó)")
            
            new_code = input("Mã SV mới: ")
            new_fullname = input("Họ tên mới: ")
            new_gpa_str = input("GPA mới: ")
            new_major = input("Chuyên ngành mới: ")

            # Chỉ tạo từ điển (dictionary) chứa các trường thực sự có dữ liệu mới
            update_data = {}
            
            # Hàm .strip() giúp loại bỏ khoảng trắng thừa. Nếu có dữ liệu mới thêm vào update_data
            if new_code.strip(): update_data['code'] = new_code
            if new_fullname.strip(): update_data['fullname'] = new_fullname
            if new_major.strip(): update_data['major'] = new_major
            if new_gpa_str.strip(): 
                try:
                    update_data['gpa'] = float(new_gpa_str)
                except ValueError:
                    print("=> Lỗi: GPA mới phải là số. Đã bỏ qua việc cập nhật GPA.")

            # Nếu update_data trống (người dùng nhấn Enter cho mọi câu hỏi)
            if not update_data:
                print("=> Bạn không nhập thông tin mới nào. Đã hủy cập nhật.")
            else:
                updated = student_service.update_student(student_id, update_data)
                if updated:
                    print("=> Cập nhật thông tin thành công!")
                else:
                    print("=> Cập nhật thất bại. Vui lòng kiểm tra lại ID sinh viên.")

        elif choice == '5':
            print("\n--- XÓA SINH VIÊN ---")
            student_id = input("Nhập ID của sinh viên cần xóa: ")
            confirm = input("Bạn có chắc chắn muốn xóa dữ liệu này không? (y/n): ")
            
            if confirm.lower() == 'y':
                deleted = student_service.delete_student(student_id)
                if deleted:
                    print("=> Đã xóa sinh viên thành công!")
                else:
                    print("=> Xóa thất bại. Không tìm thấy sinh viên với ID này.")
            else:
                print("=> Đã hủy thao tác xóa.")

        elif choice == '0':
            print("\nCảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            break # Phá vỡ vòng lặp, kết thúc chương trình
        
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 5.")

# Đảm bảo hàm main() chỉ chạy khi file này được gọi trực tiếp
if __name__ == "__main__":
    main()