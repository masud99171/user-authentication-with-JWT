from fastapi import FastAPI, Depends,HTTPException, status
import model
from typing import Annotated
from sqlalchemy.orm import Session
from database import engine, sessionlocal
from model import todos,users
from pydantic import BaseModel, Field
from typing import Optional
from router import auth,admin
from router.auth import get_current_user
app = FastAPI()

class todo(BaseModel):
    id :int
    title :str
    description :str = Field(max_length=100)
    priority : int = Field(gt=0,lt = 6)
    completed : bool

class todo_update(BaseModel):
    title :Optional[str] = Field(default=None)
    description :Optional[str] = Field(default=None,max_length=100)
    priority : Optional[int] = Field(default=None,gt=0,lt = 6)
    completed : Optional[bool] =Field(default=None)

model.base.metadata.create_all(bind=engine)
app.include_router(auth.router)
app.include_router(admin.router)




def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict,Depends(get_current_user)]


@app.get('/')
def read_todos(user : user_dependency,db: db_dependency):
    if user is None:
             raise HTTPException(status_code=401,detail='Failed Authentication')
    return db.query(todos).filter(todos.owner_id == user.get('id')).all()


@app.get('/todo/{todo_id}')
def a_todo(user : user_dependency,db : db_dependency,todo_id:int):
     
    if user is None:
        raise HTTPException(status_code=401,detail='Failed Authentication')
     
@app.get('/')
def read_todos(user : user_dependency,db: db_dependency):
    if user is None:
             raise HTTPException(status_code=401,detail='Failed Authentication')
    return db.query(todos).filter(todos.owner_id == user.get('id')).all()


@app.get('/todo/{todo_id}')
def a_todo(user : user_dependency,db : db_dependency,todo_id:int):
     
    if user is None:
        raise HTTPException(status_code=401,detail='Failed Authentication')
     
    todo= db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == todo_id).first()
    if todo is not None:
        return todo
    else:
        raise HTTPException(status_code = 404 , detail='to do not found')


# @app.post('/create')
# def create_todos(user : user_dependency,db: db_dependency , new_todo : todo):
#     if user is None:
#          raise HTTPException(status_code=401,detail='Failed Authentication')
    
#     todo_model = todo
#     todo= db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == todo_id).first()
#     if todo is not None:
#         return todo
#     else:
#         raise HTTPException(status_code = 404 , detail='to do not found')


@app.post('/create')
def create_todos(user : user_dependency,db: db_dependency , new_todo : todo):
    if user is None:
         raise HTTPException(status_code=401,detail='Failed Authentication')
    
    todo_model = todos(**new_todo.model_dump(),owner_id = user.get('id'))
    db.add(todo_model)
    db.commit()
    return "kaj hoye geche"

@app.put('/edit/{todo_id}')
def update_todo(user : user_dependency,db : db_dependency,todo_id:int,update_todo: todo_update):

    if user is None:
         raise HTTPException(status_code=401,detail='Failed Authentication')
    
    todo= db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == todo_id).first()
    if todo is  None:
        raise HTTPException(status_code = 404 , detail='to do not found')

    update_data = update_todo.model_dump(exclude_unset=True) # sudhu oi val ke niye kaj kore jeta input e ache ,, jeta nai oita niye somossa kore na

    for key , val in update_data.items():
         setattr(todo,key,val)
    db.commit()
    return 'kaj hoyeche'

 
@app.delete('/delete/{todo_id}')
def delete_todo(user : user_dependency,db : db_dependency,todo_id:int):
    if user is None:
             raise HTTPException(status_code=401,detail='Failed Authentication')
    todo= db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == todo_id).first()
    if todo is  None:
        raise HTTPException(status_code = 404 , detail='to do not found')

    db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == todo_id).delete()
    db.commit()
    return 'delete kora hoye geche'




@app.get('/user')
def read_todos(user : user_dependency,db: db_dependency):
    if user is None:
             raise HTTPException(status_code=401,detail='Failed Authentication')
    print("DEBUG user:", user)
    print("DEBUG db_user:", db.query(users).filter(users.id == user.get('user_id')).first())

    return db.query(users).filter(users.id == user.get('user_id')).first()

