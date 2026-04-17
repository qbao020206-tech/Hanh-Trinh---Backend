# student_service.py
from database import get_db_connection

def create_student(code: str, fullname: str, gpa: float, major: str):
    """Thêm sinh viên mới bằng lệnh INSERT"""
    conn = get_db_connection()
    if not conn: return None
    
    try:
        cursor = conn.cursor()
        # Câu lệnh SQL có RETURNING * để lấy lại dữ liệu vừa thêm
        sql = """
            INSERT INTO students (code, fullname, gpa, major) 
            VALUES (%s, %s, %s, %s) RETURNING *;
        """
        # Tránh lỗi SQL Injection bằng cách truyền tham số qua tuple
        cursor.execute(sql, (code, fullname, gpa, major))
        new_student = cursor.fetchone() # Lấy 1 kết quả trả về
        
        conn.commit() # Lệnh bắt buộc để lưu thay đổi vào DB
        return new_student
    except Exception as e:
        print(f"Lỗi khi thêm: {e}")
        conn.rollback() # Hủy thay đổi nếu có lỗi
    finally:
        cursor.close()
        conn.close() # Luôn đóng kết nối khi xong việc

def get_all_students():
    """Lấy danh sách tất cả sinh viên bằng lệnh SELECT"""
    conn = get_db_connection()
    if not conn: return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students;")
        return cursor.fetchall() # Lấy tất cả kết quả
    finally:
        cursor.close()
        conn.close()

def update_student(student_id: str, update_data: dict):
    """Cập nhật thông tin sinh viên bằng lệnh UPDATE"""
    # Vì update_data là một dict có thể chứa nhiều trường khác nhau,
    # chúng ta linh hoạt tạo câu lệnh SQL dựa trên dict này
    conn = get_db_connection()
    if not conn: return None
    
    try:
        cursor = conn.cursor()
        
        # Tạo chuỗi "cột1 = %s, cột2 = %s"
        set_clause = ", ".join([f"{key} = %s" for key in update_data.keys()])
        values = list(update_data.values())
        values.append(student_id) # Thêm ID vào cuối mảng giá trị cho phần WHERE
        
        sql = f"UPDATE students SET {set_clause} WHERE id = %s RETURNING *;"
        
        cursor.execute(sql, tuple(values))
        updated_student = cursor.fetchone()
        conn.commit()
        return updated_student
    finally:
        cursor.close()
        conn.close()

def delete_student(student_id: str):
    """Xóa sinh viên bằng lệnh DELETE"""
    conn = get_db_connection()
    if not conn: return None
    
    try:
        cursor = conn.cursor()
        sql = "DELETE FROM students WHERE id = %s RETURNING *;"
        cursor.execute(sql, (student_id,))
        deleted_student = cursor.fetchone()
        conn.commit()
        return deleted_student
    finally:
        cursor.close()
        conn.close()

def search_students_by_name(search_name: str):
    """Tìm kiếm sinh viên bằng lệnh SELECT ... ILIKE"""
    conn = get_db_connection()
    if not conn: return []
    
    try:
        cursor = conn.cursor()
        sql = "SELECT * FROM students WHERE fullname ILIKE %s;"
        # ILIKE cần ký tự % để tìm chuỗi con
        cursor.execute(sql, (f"%{search_name}%",))
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()