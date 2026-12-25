from fastapi import FastAPI, APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from model import users
from fastapi.responses import JSONResponse
from passlib.context import CryptContext
from typing import Annotated
from sqlalchemy.orm import Session
from database import sessionlocal
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError
from datetime import timedelta, datetime, timezone
from router.auth import get_current_user
from model import todos


router = APIRouter()




def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict,Depends(get_current_user)]


@router.get('/admin/todo')
def read_all(user : user_dependency,db: db_dependency):
    if user is None or user.get('role') != 'admin':
             raise HTTPException(status_code=401,detail='Failed Authentication')
    return db.query(todos).all()



@router.delete('/admin/delete/{todo_id}')
def delete_todo(user : user_dependency,db : db_dependency,todo_id:int):
    if user is None or user.get('role') != 'admin':
             raise HTTPException(status_code=401,detail='Failed Authentication')

    
    todo= db.query(todos).filter(todos.id == todo_id).first()
    if todo is  None:
        raise HTTPException(status_code = 404 , detail='to do not found')

    db.query(todos).filter(todos.id == todo_id).delete()
    db.commit()
    return 'delete kora hoye geche'