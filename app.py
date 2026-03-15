from flask import Flask, render_template
import config
from routes.auth import auth
from routes.ak import ak
from models import db
from middleware.middleware import init_middleware

app = Flask(__name__)
app.config.from_object(config)

db.init_app(app)

# 注册蓝图
app.register_blueprint(auth, url_prefix="/api/auth")
app.register_blueprint(ak, url_prefix="/api/ak")
init_middleware(app)

# 页面路由
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login")
def login_page():
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=3000)