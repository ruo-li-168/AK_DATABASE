import os

DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")  # 本地开发用 127.0.0.1，容器里用 db
DB_USER = "root"
DB_PASSWORD = "123456"
DB_PORT = 3306
DB_NAME = "test"

SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
SQLALCHEMY_TRACK_MODIFICATIONS = False
SECRET_KEY = "rouli-secret-key"