from flask import Flask, g, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor # Giúp trả về dữ liệu dạng Dictionary dễ đọc

app = Flask(__name__)

# Thay thế bằng chuỗi kết nối URI bạn lấy từ Supabase
DATABASE_URI = "postgresql://postgres.ceikayqgjpdszxhsyply:Hiqbao020206@aws-1-ap-southeast-1.pooler.supabase.com:6543/postgres"

def get_db():
    """Hàm khởi tạo kết nối cơ sở dữ liệu"""
    if 'db' not in g:
        # Mở kết nối tới Supabase
        g.db = psycopg2.connect(DATABASE_URI)
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    """Hàm tự động đóng kết nối khi xử lý xong request"""
    db = g.pop('db', None)
    if db is not None:
        db.close()

# --- CHÚNG TA SẼ VIẾT CÁC API CRUD Ở ĐÂY ---

# API mẫu kiểm tra kết nối
@app.route('/', methods=['GET'])
def index():
    try:
        conn = get_db()
        return jsonify({"message": "Đã kết nối thành công với Supabase PostgreSQL!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)