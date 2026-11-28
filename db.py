from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/demo_db"
DATABASE_URL = "postgresql+psycopg2://order_db_vyod_user:OROc2ORjna6oamCWF9tb6pJi23xwnQy4@dpg-dc4p0c8u01pc73esa5g0-a.oregon-postgres.render.com/order_db_vyod"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()