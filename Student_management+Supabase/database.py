# database.py
import psycopg2
from psycopg2.extras import RealDictCursor
import config

def get_db_connection():
    """
    Hàm này tạo và trả về một kết nối trực tiếp tới PostgreSQL.
    Mỗi khi cần thao tác với DB, chúng ta sẽ gọi hàm này.
    """
    try:
        # cursor_factory=RealDictCursor giúp dữ liệu trả về giống dạng JSON/Dictionary
        conn = psycopg2.connect(config.DB_CONNECTION_STRING, cursor_factory=RealDictCursor)
        return conn
    except Exception as e:
        print(f"Lỗi kết nối cơ sở dữ liệu: {e}")
        return None