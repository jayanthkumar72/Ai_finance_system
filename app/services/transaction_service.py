from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionUpdate


def create_transaction(db: Session, payload: TransactionCreate) -> Transaction:
    transaction = Transaction(
        title=payload.title,
        amount=payload.amount,
        type=payload.type,
        category=payload.category,
        transaction_date=payload.transaction_date,
        notes=payload.notes,
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def get_transactions(
    db: Session,
    type: str | None = None,
    category: str | None = None,
):
    query = db.query(Transaction)

    if type:
        query = query.filter(Transaction.type == type.lower().strip())

    if category:
        query = query.filter(Transaction.category == category.lower().strip())

    return query.order_by(Transaction.transaction_date.desc()).all()


def get_transaction_by_id(db: Session, transaction_id: int):
    return db.query(Transaction).filter(Transaction.id == transaction_id).first()


def update_transaction(db: Session, transaction_id: int, payload: TransactionUpdate):
    transaction = get_transaction_by_id(db, transaction_id)
    if not transaction:
        return None

    update_data = payload.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(transaction, key, value)

    db.commit()
    db.refresh(transaction)
    return transaction


def delete_transaction(db: Session, transaction_id: int) -> bool:
    transaction = get_transaction_by_id(db, transaction_id)
    if not transaction:
        return False

    db.delete(transaction)
    db.commit()
    return True