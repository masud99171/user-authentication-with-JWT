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
from typing import Optional

router = APIRouter()

bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated='auto')
OAuth2_bearer = OAuth2PasswordBearer(tokenUrl='login')
SECRAET_KEY = '2edc4b0a4683e67e33cce0e31f058d58f88206829c770a12437752086ec6210b'
ALGORITHM = "HS256"


class create_users(BaseModel):
    email: str
    username: str
    first_name: str
    last_name: str
    password: str
    role: str
    phone:str


class user_update(BaseModel):
    email :Optional[str] = Field(default=None)
    username :Optional[str] = Field(default=None)
    first_name : Optional[str] = Field(default=None)
    last_name : Optional[str] =Field(default=None)
    phone :Optional[str] = Field(default=None)


class pass_update(BaseModel):
    curr_pass : str
    new_pass : str

def authenticate_user(name, password, db):
    user = db.query(users).filter(users.username == name).first()

    if user is None:
        return False
    if bcrypt_context.verify(password, user.hash_password):
        return user
    else:
        return False


def create_access_token(username: str, user_id: int, role: str,  expires_delta: timedelta):
    encode = {'sub': username, 'id': user_id, 'role': role}
    expires = datetime.now(timezone.utc) + expires_delta
    encode.update({'exp': expires})
    return jwt.encode(encode, SECRAET_KEY, algorithm=ALGORITHM)


def get_current_user(token: Annotated[str, Depends(OAuth2_bearer)]):
    try:
        payload = jwt.decode(token, SECRAET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get('sub')
        user_id: int = payload.get('id')
        role: str = payload.get('role')

        if username is None or user_id is None:
            raise HTTPException(status_code=404, detail="user not found")
        return {'username': username, 'id': user_id, 'role': role}

    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate user")


def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict,Depends(get_current_user)]


@router.post('/createuser')
def create_users(db: db_dependency, new_user: create_users):
    user_model = users(
        email=new_user.email,
        username=new_user.username,
        first_name=new_user.first_name,
        last_name=new_user.last_name,
        hash_password=bcrypt_context.hash(new_user.password),
        role=new_user.role,
        phone = new_user.phone
    )
    # return user_model

    db.add(user_model)
    db.commit()
    return JSONResponse(status_code=201, content={'massage': 'user created successfully'})


@router.post('/login')
def login_user(db: db_dependency, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = authenticate_user(form_data.username, form_data.password, db)
    if not user:
        return "Failed Authenticated"

    token = create_access_token(
        user.username, user.id, user.role, timedelta(minutes=(30)))
    return {'access_token': token, 'token_type': 'bearer'}


@router.put('/edituser')
def update_user(user : user_dependency,db : db_dependency,update_user: user_update):

    if user is None:
         raise HTTPException(status_code=401,detail='Failed Authentication')
    
    user= db.query(users).filter(users.id == user.get('id')).first()
    # if user is  None:
    #     raise HTTPException(status_code = 404 , detail='User not found')   eta lagbe na karon upore eta niye agei error deoa hoyeche

    update_data = update_user.model_dump(exclude_unset=True) # sudhu oi val ke niye kaj kore jeta input e ache ,, jeta nai oita niye somossa kore na

    for key , val in update_data.items():
         if hasattr(user, key):
            setattr(user, key, val)
    db.commit()
    db.refresh(user)
    return JSONResponse(status_code=200,content={'massage' : 'User update successfully'})



@router.put('/password_update')
def update_password(user : user_dependency,db : db_dependency,update_password: pass_update):

    if user is None:
         raise HTTPException(status_code=401,detail='Failed Authentication')
    # ailed Authentication
    user= db.query(users).filter(users.id == user.get('id')).first()

    if not  bcrypt_context.verify(update_password.curr_pass , user.hash_password):
        raise HTTPException(status_code=401,detail='Worng password')
    
    user.hash_password =bcrypt_context.hash(update_password.new_pass) 
    db.add(user)
    db.commit()
    return JSONResponse(status_code=200,content={'massage' : 'password updated successfully'})


