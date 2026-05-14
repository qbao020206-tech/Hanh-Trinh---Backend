from flask import Flask, request, jsonify
import bcrypt
import jwt
import datetime
from functools import wraps

app = Flask(__name__)
SECRET_KEY = "khoa_bi_mat_cua_bao" # Khóa này dùng để ký JWT

# Mô phỏng cơ sở dữ liệu lưu trữ thông tin người dùng
# Cấu trúc: { "username": {"password": b"hashed_pw", "role": "user"} }
users_db = {}

# ---------------------------------------------------------
# Middleware: Bảo vệ API, yêu cầu phải có Token hợp lệ
# ---------------------------------------------------------
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({"error": "Thiếu Token! Vui lòng đăng nhập."}), 401
        
        try:
            # Token thường có dạng "Bearer <chuỗi_token>", ta lấy phần thứ 2
            token = token.split(" ")[1]
            # Giải mã token để lấy thông tin bên trong (Payload)
            data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            current_user = data['user']
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token đã hết hạn!"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Token không hợp lệ!"}), 401
            
        return f(current_user, *args, **kwargs)
    return decorated

# ---------------------------------------------------------
# 1. API Đăng ký (Register)
# ---------------------------------------------------------
@app.route('/', methods=['GET'])
def home():
    return "<h1>Máy chủ Auth Service đang hoạt động tuyệt vời!</h1><p>Hãy dùng Postman để kiểm tra các API /register và /login.</p>"

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Vui lòng nhập đủ username và password"}), 400

    if username in users_db:
        return jsonify({"error": "Tài khoản đã tồn tại!"}), 400

    # Băm mật khẩu
    hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    
    # Lưu vào "Database" kèm theo một số thông tin giả định
    users_db[username] = {
        "password": hashed_pw,
        "role": "nhan_vien",
        "created_at": str(datetime.datetime.now().date())
    }
    
    return jsonify({"message": f"Tạo tài khoản {username} thành công!"}), 201

# ---------------------------------------------------------
# 2. API Đăng nhập (Login)
# ---------------------------------------------------------
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user_record = users_db.get(username)

    # Kiểm tra user có tồn tại và password có khớp mã băm không
    if not user_record or not bcrypt.checkpw(password.encode('utf-8'), user_record["password"]):
        return jsonify({"error": "Sai tài khoản hoặc mật khẩu!"}), 401

    # Tạo Payload chứa thông tin cơ bản và hạn sử dụng (1 giờ)
    payload = {
        "user": username,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }
    
    # Tạo JWT
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    return jsonify({
        "message": "Đăng nhập thành công!",
        "token": token
    }), 200

# ---------------------------------------------------------
# 3. API Lấy thông tin cá nhân (Get Me)
# ---------------------------------------------------------
@app.route('/me', methods=['GET'])
@token_required # Bật khiên bảo vệ cho API này
def get_me(current_user):
    # Lấy thông tin user từ DB dựa vào tên user được giải mã từ Token
    user_info = users_db.get(current_user)
    
    if not user_info:
        return jsonify({"error": "Không tìm thấy thông tin người dùng!"}), 404

    # Trả về thông tin (tuyệt đối không trả về password)
    return jsonify({
        "username": current_user,
        "role": user_info["role"],
        "account_created": user_info["created_at"]
    }), 200

if __name__ == '__main__':
    # Chạy server ở cổng 5000
    app.run(debug=True, port=5000)