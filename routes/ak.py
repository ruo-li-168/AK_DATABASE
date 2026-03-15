from flask import Blueprint, request,g
from models import AddAKReq, GroupReq,AddGroupReq,AddAKtoAKGroup
from service import ak as s
import const as c

ak=Blueprint("ak",__name__)

# 添加ak
@ak.route("/add_ak",methods=["POST"])
def add_ak():
    try:
        reqjson=request.get_json()
    except TypeError:
        return {"code": c.CODE_INVALID_PARAM, "msg": "请求参数错误"}
    req=AddAKReq(**reqjson)
    user_id=g.user_id

    code,msg,akid=s.add_ak(req,user_id)
    return {"code": code, "id":akid,"msg": msg},code
# 删除ak
@ak.route("/delete_ak/<int:ak_id>",methods=["DELETE"])
def delete_ak(ak_id:int):
    code,msg=s.delete_ak(ak_id)
    return {"code":code,"msg":msg}

# 查询ak
@ak.route("/get_ak/<string:group_id>",methods=["GET"])
def get_ak(group_id:str):
    user_id=g.user_id
    gid = -1 if group_id == "all" else int(group_id)
    code, aks=s.get_ak(gid,user_id)
    return {"code":code,"data":aks}

# 更新ak
@ak.route("/update_ak/<int:ak_id>",methods=["PUT"])
def update_ak(ak_id:int):
    reqjson=request.get_json()
    req=AddAKReq(**reqjson)
    user_id=g.user_id
    code,msg=s.update_ak(ak_id,user_id,req.sitename,req.account,req.password,req.url,req.note,req.group_id)
    return {"code":code,"msg":msg}


# 添加akgroup
@ak.route("/add_akgroup",methods=["POST"])
def add_akgroup():
    user_id=g.user_id
    reqjson=request.get_json()
    req=AddGroupReq(**reqjson)
    code,msg,groupid=s.add_akgroup(user_id,req.add_list,req.groupname)
    return {
        "code":code,
        "id":groupid,
        "msg":msg
    }
# 解散分组：分组内ak回到默认group，分组消失
@ak.route("/delete_akgroup/<int:group_id>",methods=["DELETE"])
def delete_akgroup(group_id:int):
    user_id=g.user_id
    code,msg=s.delete_akgroup(group_id,user_id)
    return {
        "code":code,
        "msg":msg
    }
    


# 查询akgroup
@ak.route("/get_akgroup",methods=["GET"])
def get_akgroup():
    user_id=g.user_id
    code,akgroup=s.get_akgroup(user_id)
    return {"code":code,"data":akgroup}

# 更新akgroup
@ak.route("/update_akgroup/<int:group_id>",methods=["PUT"])
def update_akgroup(group_id:int):
    reqjson=request.get_json()
    req=GroupReq(**reqjson)
    user_id=g.user_id
    code,msg=s.update_akgroup(group_id,user_id,req.groupname)
    return {"code":code,"msg":msg}

# 添加/删除ak到akgroup中
@ak.route("/ak_to_akgroup/<int:group_id>",methods=["POST"])
def ak_to_akgroup(group_id:int):
    reqjson=request.get_json()
    req=AddAKtoAKGroup(**reqjson)
    user_id=g.user_id
    code,msg=s.ak_to_akgroup(req.add_list,user_id,req.delete_list,group_id)
    return {
        "code":code,
        "msg":msg
    }