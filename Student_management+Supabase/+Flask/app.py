# app.py
from flask import Flask, jsonify, request
from config import Config
import student_service

app = Flask(__name__)
app.config.from_object(Config)
# Thêm đường dẫn gốc (Trang chủ)
@app.route('/', methods=['GET'])

# --- 1. GET: Lấy danh sách sinh viên ---
@app.route('/api/students', methods=['GET'])
def get_students():
    try:
        students = student_service.get_all_students()
        return jsonify({
            "status": "success",
            "count": len(students),
            "data": students
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# --- 2. POST: Thêm sinh viên mới ---
@app.route('/api/students', methods=['POST'])
def add_student():
    try:
        # Lấy dữ liệu JSON từ yêu cầu người dùng gửi lên
        data = request.get_json()
        
        # Gọi hàm tạo từ student_service
        new_student = student_service.create_student(
            code=data.get('code'),
            fullname=data.get('fullname'),
            gpa=float(data.get('gpa')),
            major=data.get('major')
        )
        return jsonify({
            "status": "success",
            "message": "Thêm sinh viên thành công!",
            "data": new_student
        }), 201 # 201 là mã thành công cho việc tạo mới
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

# --- 3. PUT: Cập nhật sinh viên theo ID ---
@app.route('/api/students/<student_id>', methods=['PUT'])
def update_student_api(student_id):
    try:
        data = request.get_json()
        updated = student_service.update_student(student_id, data)
        if updated:
            return jsonify({"status": "success", "data": updated}), 200
        return jsonify({"status": "error", "message": "Không tìm thấy sinh viên"}), 404
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

# --- 4. DELETE: Xóa sinh viên theo ID ---
@app.route('/api/students/<student_id>', methods=['DELETE'])
def delete_student_api(student_id):
    try:
        deleted = student_service.delete_student(student_id)
        if deleted:
            return jsonify({"status": "success", "message": "Đã xóa thành công"}), 200
        return jsonify({"status": "error", "message": "Không tìm thấy ID để xóa"}), 404
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)