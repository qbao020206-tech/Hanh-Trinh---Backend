# app/routes.py
from flask import Blueprint, jsonify
from app.models import todos # Nhập dữ liệu từ model

# Tạo một Blueprint có tên là 'api'
api_bp = Blueprint('api', __name__)

# --- API 1: Hello World ---
# Route này để kiểm tra xem API của chúng ta đã chạy thành công chưa
@api_bp.route('/', methods=['GET'])
def hello_world():
    # jsonify giúp chuyển đổi từ điển (dictionary) của Python thành định dạng JSON chuẩn
    return jsonify({"message": "Hello World! API To-do List đang hoạt động."})

# --- API 2: GET toàn bộ công việc ---
@api_bp.route('/todos', methods=['GET'])
def get_all_todos():
    return jsonify({
        "status": "success",
        "todos": todos
    })