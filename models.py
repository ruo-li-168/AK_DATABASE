from flask_sqlalchemy import SQLAlchemy
from dataclasses import dataclass

db=SQLAlchemy()

class User(db.Model):
    __tablename__="user"

    id=db.Column(db.Integer,primary_key=True,autoincrement=True)
    username=db.Column(db.String(64),nullable=False)
    password=db.Column(db.String(256),nullable=False)

class AK(db.Model):
    __tablename__="ak"

    id=db.Column(db.Integer,primary_key=True,autoincrement=True)
    userid=db.Column(db.Integer,nullable=False)
    group_id=db.Column(db.Integer,nullable=False,default=0)
    sitename=db.Column(db.String(128),nullable=False)
    account=db.Column(db.String(128),nullable=False)
    url=db.Column(db.String(256),nullable=True)
    note=db.Column(db.String(256),nullable=True)
    password=db.Column(db.String(256),nullable=False)
    is_deleted=db.Column(db.Integer,nullable=False,default=0)
    
    def to_dict(self):
        return {
            "id":self.id,
            "sitename":self.sitename,
            "account":self.account,
            "url":self.url,
            "note":self.note,
            "password":self.password,
        }
class AKGroup(db.Model):
    __tablename__="akgroup"

    id=db.Column(db.Integer,primary_key=True,autoincrement=True)
    userid=db.Column(db.Integer,nullable=False)
    groupname=db.Column(db.String(64),nullable=False)

    def to_dict(self):
        return {
            "id":self.id,
            "groupname":self.groupname
        }
@dataclass
class AddAKReq:
    sitename:str
    account:str
    password:str
    group_id:int=0
    url:str=""
    note:str=""

@dataclass
class GroupReq:
    groupname:str

@dataclass
class AddGroupReq:
    groupname:str
    add_list:list[int] # 要添加的ak_id列表

@dataclass
class AddAKtoAKGroup:
    add_list:list[int]    # 要加入分组的ak_id列表
    delete_list:list[int] # 要移出分组的ak_id列表

