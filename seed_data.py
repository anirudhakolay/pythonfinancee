from app.database import SessionLocal, engine
from app import models, schemas, crud
from datetime import datetime, timedelta
import random

def seed():
    db = SessionLocal()
    # Create DB tables
    models.Base.metadata.create_all(bind=engine)

    # 1. Create Users
    users_data = [
        {"username": "admin", "email": "admin@example.com", "password": "password", "role": models.UserRole.ADMIN},
        {"username": "analyst", "email": "analyst@example.com", "password": "password", "role": models.UserRole.ANALYST},
        {"username": "viewer", "email": "viewer@example.com", "password": "password", "role": models.UserRole.VIEWER},
    ]

    created_users = []
    for u in users_data:
        db_user = crud.get_user_by_username(db, username=u["username"])
        if not db_user:
            db_user = crud.create_user(db, schemas.UserCreate(**u))
            print(f"Created user: {u['username']} (ID: {db_user.id}, Role: {db_user.role})")
        created_users.append(db_user)

    admin_user = created_users[0]

    # 2. Create Transactions for Admin
    categories = ["Food", "Rent", "Salary", "Transport", "Entertainment", "Shopping"]
    types = [models.TransactionType.INCOME, models.TransactionType.EXPENSE]

    for i in range(20):
        t_type = random.choice(types)
        amount = random.uniform(50, 2000) if t_type == models.TransactionType.INCOME else random.uniform(5, 200)
        
        # Pick category based on type
        if t_type == models.TransactionType.INCOME:
            category = "Salary" if random.random() > 0.3 else "Bonus"
        else:
            category = random.choice(["Food", "Rent", "Transport", "Shopping"])

        t_date = datetime.utcnow() - timedelta(days=random.randint(0, 150))
        
        crud.create_transaction(
            db, 
            schemas.TransactionCreate(
                amount=amount,
                type=t_type,
                category=category,
                date=t_date,
                notes=f"Sample transaction {i+1}"
            ), 
            user_id=admin_user.id
        )
    
    print(f"Added 20 sample transactions for user: {admin_user.username}")
    db.close()

if __name__ == "__main__":
    seed()
