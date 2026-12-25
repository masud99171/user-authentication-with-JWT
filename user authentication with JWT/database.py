from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# SQLALCHEMY_DATABASE_URL = 'mysql+pymysql://root:julfikar999+@127.0.0.1:3306/TodoApplicationDatabase'     # that is for my-sql
# SQLALCHEMY_DATABASE_URL = 'postgresql+psycopg2://postgres:julfikar999+@localhost/TodoApplicationDatabase'   # that is for postgresql
# SQLALCHEMY_DATABASE_URL = 'sqlite:///./todosapp.db'    # that is for sql-lite
SQLALCHEMY_DATABASE_URL = 'postgresql://postgres.agkzzwakltvenyaeypxd:julfikar999@aws-1-ap-south-1.pooler.supabase.com:5432/postgres'    # from supabase

engine = create_engine(SQLALCHEMY_DATABASE_URL)
sessionlocal = sessionmaker(autoflush=False, autocommit = False , bind=engine)
base = declarative_base()