from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/demo_db"
DATABASE_URL = "postgresql+psycopg2://order_db_2ojk_user:IkisoJBAVm2b5NUkNFRoDslUVEOHKWmF@dpg-dc4o18ou01pc73eotgk0-a.oregon-postgres.render.com/order_db_2ojk"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()