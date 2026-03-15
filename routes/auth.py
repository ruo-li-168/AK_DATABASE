from flask import Blueprint, request,session
from service import auth as s
import const as c
auth=Blueprint("auth",__name__)
@auth.route("/login",methods=["POST"])
def login():
    req=request.get_json()
    username=req.get("username")
    password=req.get("password")
   
    user_id,code,msg=s.login(username,password)
    if user_id is None:
        return {"code": code, "msg": msg}
    session["user_id"]=user_id
    return {"code": code, "msg": msg}

@auth.route("/logout",methods=["GET"])
def logout():
    session.clear()
    return {"code": c.CODE_SUCCESS, "msg": "退出成功"}