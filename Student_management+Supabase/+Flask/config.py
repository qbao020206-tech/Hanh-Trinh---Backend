# config.py
import os

class Config:
    """Cấu hình cơ bản cho ứng dụng Flask"""
    # Thay bằng Connection String Supabase của bạn
    # Trong thực tế, người ta hay dùng os.getenv() để bảo mật, nhưng tạm thời mình gán cứng để bạn dễ hiểu
    DB_CONNECTION_STRING = "postgresql://postgres.ceikayqgjpdszxhsyply:Hiqbao020206@aws-1-ap-southeast-1.pooler.supabase.com:6543/postgres"
    
    # Cấu hình bảo mật cơ bản của Flask (Tùy chọn nhưng nên có)
    SECRET_KEY = "mot_chuoi_bi_mat_bat_ky_cho_flask"