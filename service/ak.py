from models import AKGroup, AddAKReq,AK,db
from sqlalchemy.exc import SQLAlchemyError
import const as c
import service.vaildate as v
def add_ak(req:AddAKReq,user_id:int):
    if not req.sitename or not req.account or not req.password:
        return c.CODE_INVALID_PARAM,"必填项不能为空",None
    ak=AK(
        userid=user_id,
        group_id=req.group_id,
        sitename=req.sitename,
        account=req.account,
        url=req.url,
        note=req.note,
        password=req.password
    )
    try:
        db.session.add(ak)
        db.session.commit()
        return c.CODE_SUCCESS,"添加成功",ak.id
    except SQLAlchemyError as e:
        db.session.rollback()
        print(f"add_ak error:{e}")
        return c.CODE_INTERNAL_ERROR,"添加失败",None

# 删除ak
def delete_ak(ak_id:int):
    if ak_id<0:
        return c.CODE_INVALID_PARAM,"ak_id不能小于0"
    try:
        ak=AK.query.filter(AK.id==ak_id).first()
        if not ak:
            return c.CODE_INVALID_PARAM,"ak不存在"
        ak.is_deleted=1
        db.session.commit()
        return c.CODE_SUCCESS,"删除成功"
    except SQLAlchemyError:
        db.session.rollback()
        return c.CODE_INTERNAL_ERROR,"删除失败"

# 查询akgroup
def get_akgroup(user_id:int):
    try:
        akgroup=AKGroup.query.filter(AKGroup.userid==user_id).all()
        return c.CODE_SUCCESS,[group.to_dict() for group in akgroup]
    except SQLAlchemyError:
        return c.CODE_INTERNAL_ERROR,"查询失败"

# 查询ak
def get_ak(group_id:int,user_id:int):
    try:
        if group_id == -1:
            # -1 表示查全部，不过滤分组
            items=AK.query.filter(AK.userid==user_id,AK.is_deleted==0).all()
        else:
            items=AK.query.filter(AK.group_id==group_id,AK.userid==user_id,AK.is_deleted==0).all()
        return c.CODE_SUCCESS,[a.to_dict() for a in items]
    except SQLAlchemyError:
        return c.CODE_INTERNAL_ERROR,"查询失败"

# 更新akgroup
def update_akgroup(group_id:int,user_id:int,groupname:str):
    if not groupname or len(groupname)>64 or group_id<0:
        return c.CODE_INVALID_PARAM,"参数错误"
    try:
        akgroup=AKGroup.query.filter(
            AKGroup.id==group_id,
            AKGroup.userid==user_id
        ).first()
        if not akgroup:
            return c.CODE_INVALID_PARAM,"akgroup不存在"
        akgroup.groupname=groupname
        db.session.commit()
        return c.CODE_SUCCESS,"更新成功"
    except SQLAlchemyError:
        db.session.rollback()
        return c.CODE_INTERNAL_ERROR,"更新失败"

# 更新ak
def update_ak(ak_id:int,user_id:int,sitename:str,account:str,password:str,url:str,note:str,group_id:int=0):
    if not sitename or not account or not password or ak_id<0:
        return c.CODE_INVALID_PARAM,"参数错误"
    try:
        ak=AK.query.filter(
            AK.id==ak_id,
            AK.userid==user_id
        ).first()
        if not ak:
            return c.CODE_INVALID_PARAM,"ak不存在"
        ak.sitename=sitename
        ak.account=account
        ak.password=password
        ak.url=url
        ak.note=note
        ak.group_id=group_id
        db.session.commit()
        return c.CODE_SUCCESS,"更新成功"
    except SQLAlchemyError:
        db.session.rollback()
        return c.CODE_INTERNAL_ERROR,"更新失败"

# 添加akgroup
def add_akgroup(user_id:int,add_list:list[int],groupname:str):
    isIn,exist_list=v.vaildate(add_list,user_id)
    if not isIn:
        return c.CODE_INTERNAL_ERROR,"查询失败",None
    group=AKGroup(
        userid=user_id,
        groupname=groupname
    )
    try:
        db.session.add(group)
        db.session.flush()
        for ak in exist_list:
            ak.group_id=group.id
        db.session.commit()
        return c.CODE_SUCCESS,"添加成功",group.id
    except SQLAlchemyError:
        db.session.rollback()
        return c.CODE_INTERNAL_ERROR,"查询错误",None


def delete_akgroup(group_id:int,userid:int):
    try:
        akgroup=AKGroup.query.filter(
            AKGroup.id==group_id,
            AKGroup.userid==userid,
        ).first()
        if not akgroup:
            return c.CODE_INVALID_PARAM,"参数错误"
        aks=AK.query.filter(
            AK.group_id==group_id,
            AK.userid==userid
        ).all()
        for ak in aks:
            ak.group_id=0
        db.session.delete(akgroup)
        db.session.commit()
        return c.CODE_SUCCESS,"删除成功"
    except SQLAlchemyError:
        db.session.rollback()
        return c.CODE_INTERNAL_ERROR,"删除失败"

def ak_to_akgroup(add_list:list[int],userid:int,delete_list:list[int],groupid:int):

    isIn,add_e_l=v.vaildate(add_list,userid)
    if not isIn:
        return c.CODE_INTERNAL_ERROR,"查询失败"
    isIn,delete_e_l=v.vaildate(delete_list,userid)
    if not isIn:
        return c.CODE_INTERNAL_ERROR,"查询失败"
    for ak in add_e_l:
        ak.group_id=groupid
    for ak in delete_e_l:
        ak.group_id=0
    try:
        db.session.commit()
        return c.CODE_SUCCESS,"成功"
    except SQLAlchemyError:
        db.session.rollback()
        return c.CODE_INTERNAL_ERROR,"失败"
