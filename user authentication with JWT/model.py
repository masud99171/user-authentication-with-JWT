from database import base
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey


class todos(base):
    __tablename__='todos'
    id = Column(Integer,primary_key = True)
    title = Column(String)
    description = Column(String)
    priority = Column(Integer)
    completed = Column(Boolean,default = False)
    owner_id =Column(Integer,ForeignKey("users.id"))


class users(base):
    __tablename__='users'
    id = Column(Integer,primary_key = True,index=True) # nije thekei id baniye nibe
    email = Column(String,unique=True)
    username = Column(String,unique=True)
    first_name = Column(String)
    last_name =Column(String)
    hash_password = Column(String)
    is_active = Column(Boolean,default=True)
    role = Column(String)
    phone = Column(String)