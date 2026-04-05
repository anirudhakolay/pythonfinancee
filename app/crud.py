from sqlalchemy.orm import Session
from sqlalchemy import func, extract, and_
from datetime import datetime, timedelta
from typing import Optional, List
from . import models, schemas

# User Operations
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, user: schemas.UserCreate):
    # Simple mock password hashing
    fake_hashed_password = f"hashed_{user.password}"
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=fake_hashed_password,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Transaction Operations
def create_transaction(db: Session, transaction: schemas.TransactionCreate, user_id: int):
    db_transaction = models.Transaction(**transaction.model_dump(), user_id=user_id)
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

def get_transactions(
    db: Session, 
    user_id: int, 
    skip: int = 0, 
    limit: int = 100,
    type: Optional[schemas.TransactionType] = None,
    category: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None
):
    query = db.query(models.Transaction).filter(models.Transaction.user_id == user_id)
    
    if type:
        query = query.filter(models.Transaction.type == type)
    if category:
        query = query.filter(models.Transaction.category == category)
    if start_date:
        query = query.filter(models.Transaction.date >= start_date)
    if end_date:
        query = query.filter(models.Transaction.date <= end_date)
        
    return query.offset(skip).limit(limit).all()

def update_transaction(db: Session, transaction_id: int, transaction: schemas.TransactionUpdate, user_id: int):
    db_transaction = db.query(models.Transaction).filter(
        models.Transaction.id == transaction_id, 
        models.Transaction.user_id == user_id
    ).first()
    
    if not db_transaction:
        return None
    
    update_data = transaction.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_transaction, key, value)
        
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

def delete_transaction(db: Session, transaction_id: int, user_id: int):
    db_transaction = db.query(models.Transaction).filter(
        models.Transaction.id == transaction_id, 
        models.Transaction.user_id == user_id
    ).first()
    
    if not db_transaction:
        return False
    
    db.delete(db_transaction)
    db.commit()
    return True

# Analytics Logic
def get_financial_summary(db: Session, user_id: int):
    # Base query for user's transactions
    base_query = db.query(models.Transaction).filter(models.Transaction.user_id == user_id)
    
    # Total Income
    total_income = db.query(func.sum(models.Transaction.amount)).filter(
        models.Transaction.user_id == user_id,
        models.Transaction.type == models.TransactionType.INCOME
    ).scalar() or 0.0
    
    # Total Expenses
    total_expenses = db.query(func.sum(models.Transaction.amount)).filter(
        models.Transaction.user_id == user_id,
        models.Transaction.type == models.TransactionType.EXPENSE
    ).scalar() or 0.0
    
    # Category Breakdown
    category_summary = db.query(
        models.Transaction.category,
        func.sum(models.Transaction.amount).label('total')
    ).filter(
        models.Transaction.user_id == user_id,
        models.Transaction.type == models.TransactionType.EXPENSE
    ).group_by(models.Transaction.category).all()
    
    # Monthly Totals (last 6 months)
    six_months_ago = datetime.utcnow() - timedelta(days=180)
    monthly_data = db.query(
        extract('year', models.Transaction.date).label('year'),
        extract('month', models.Transaction.date).label('month'),
        models.Transaction.type,
        func.sum(models.Transaction.amount).label('total')
    ).filter(
        models.Transaction.user_id == user_id,
        models.Transaction.date >= six_months_ago
    ).group_by('year', 'month', models.Transaction.type).all()
    
    # Process monthly data into a cleaner structure
    monthly_summary = {}
    for year, month, trans_type, total in monthly_data:
        month_str = f"{int(year)}-{int(month):02d}"
        if month_str not in monthly_summary:
            monthly_summary[month_str] = {"month": month_str, "income": 0, "expense": 0}
        if trans_type == models.TransactionType.INCOME:
            monthly_summary[month_str]["income"] = total
        else:
            monthly_summary[month_str]["expense"] = total
    
    # Recent Activity (last 5)
    recent = base_query.order_by(models.Transaction.date.desc()).limit(5).all()
    
    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "current_balance": total_income - total_expenses,
        "category_breakdown": [{"category": c, "total": t} for c, t in category_summary],
        "monthly_totals": list(monthly_summary.values()),
        "recent_activity": recent
    }
