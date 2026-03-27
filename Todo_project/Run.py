# run.py
from app import create_app

app = create_app()

if __name__ == '__main__':
    # Chạy ứng dụng Flask
    app.run()