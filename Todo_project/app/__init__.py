# app/__init__.py
from flask import Flask
from config import Config

def create_app():
    # Khởi tạo app
    app = Flask(__name__)
    
    # Nạp cấu hình từ class Config trong file config.py
    app.config.from_object(Config)
    
    # Nhập và đăng ký Blueprint
    from app.routes import api_bp
    app.register_blueprint(api_bp)
    
    return app