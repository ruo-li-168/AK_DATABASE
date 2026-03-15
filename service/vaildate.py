from sqlalchemy.exc import SQLAlchemyError
from models import AK
def vaildate(ak_list:list[int], userid:int):
    if len(ak_list)==0:
        return True,[]
    try:
        ak=AK.query.filter(
            AK.id.in_(ak_list),
            AK.userid==userid
        ).all()
        return True,ak
    except SQLAlchemyError:
        return False,None
