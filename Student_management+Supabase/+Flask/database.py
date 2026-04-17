# database.py
import psycopg2
from psycopg2.extras import RealDictCursor
from config import Config # Import Class Config

def get_db_connection():
    """Tạo kết nối tới PostgreSQL sử dụng cấu hình của Flask"""
    try:
        conn = psycopg2.connect(Config.DB_CONNECTION_STRING, cursor_factory=RealDictCursor)
        return conn
    except Exception as e:
        print(f"Lỗi kết nối DB: {e}")
        return None