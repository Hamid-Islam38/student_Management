from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE_URL ="mysql+pymysql://root:root@localhost:3306/student_management"

DATABASE_URL ="postgresql+psycopg2://student_db1_z34u_user:RuhwvBXqDYsjIEm2NdFupURl6goLpzaO@dpg-dcci4fnf3r2c73fl6hpg-a.ohio-postgres.render.com/student_db1_z34u"
engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(autocommit=False, autoflush=False,bind=engine)
Base = declarative_base()
