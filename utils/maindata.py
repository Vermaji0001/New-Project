from sqlalchemy import create_engine
from env.private_data import DATABASE_URL
from sqlalchemy.orm import sessionmaker,declarative_base,Session




engine=create_engine(DATABASE_URL,echo=True)
sessionlocal=sessionmaker(bind=engine,autoflush=False,autocommit=False)
Base=declarative_base()


def get_db():
    db:Session=sessionlocal()
    try:
        yield db
    finally:
        db.close    