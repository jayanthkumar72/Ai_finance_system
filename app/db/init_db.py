from app.db.base import Base
from app.db.session import engine
from app.models.transaction import Transaction
from app.models.category import Category


def create_tables():
    Base.metadata.create_all(bind=engine)