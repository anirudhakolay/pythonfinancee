from pydantic import BaseModel, EmailStr, Field, ConfigDict
from datetime import datetime
from typing import List, Optional, Dict
from enum import Enum

class UserRole(str, Enum):
    VIEWER = "viewer"
    ANALYST = "analyst"
    ADMIN = "admin"

class TransactionType(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"

# User Schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: UserRole = UserRole.VIEWER

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# Transaction Schemas
class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0)
    type: TransactionType
    category: str
    date: datetime = Field(default_factory=datetime.utcnow)
    notes: Optional[str] = None

class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(BaseModel):
    amount: Optional[float] = Field(None, gt=0)
    type: Optional[TransactionType] = None
    category: Optional[str] = None
    date: Optional[datetime] = None
    notes: Optional[str] = None

class TransactionResponse(TransactionBase):
    id: int
    user_id: int
    model_config = ConfigDict(from_attributes=True)

# Analytics Schemas
class CategoryBreakdown(BaseModel):
    category: str
    total: float

class MonthlyTotal(BaseModel):
    month: str
    income: float
    expense: float

class FinancialSummary(BaseModel):
    total_income: float
    total_expenses: float
    current_balance: float
    category_breakdown: List[CategoryBreakdown]
    monthly_totals: List[MonthlyTotal]
    recent_activity: List[TransactionResponse]
