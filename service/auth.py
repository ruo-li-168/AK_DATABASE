from models import db
from models import User
import const as c

def login(username, password):
    if not username or not password:
        return None,c.CODE_INVALID_PARAM,"用户名或者密码输入不完整"
    user=User.query.filter_by(username=username).first()

    if user is None:
        user=User(username=username,password=password)
        db.session.add(user)
        db.session.commit()
        return user.id,c.CODE_SUCCESS,"注册成功"
    if user and user.password!=password:
        return None,c.CODE_INVALID_PARAM,"密码错误"
    
    return user.id,c.CODE_SUCCESS,"登录成功"