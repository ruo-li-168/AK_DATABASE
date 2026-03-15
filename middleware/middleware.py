from flask import request, session,g
def init_middleware(app):
    @app.before_request
    def check_login():
        print("check_login--------------------")
        public_routers=[
            "/api/auth/login",
            "/login",
            "/",
        ]
        if request.path in public_routers or request.path.startswith("/static/"):
            return
        if not session.get("user_id"):
            return {"code": 401, "msg": "请先登录"}
        g.user_id=session.get("user_id")