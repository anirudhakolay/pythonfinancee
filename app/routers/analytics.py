from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud, schemas, models
from ..database import get_db
from ..auth.roles import is_analyst

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)

@router.get("/summary", response_model=schemas.FinancialSummary)
def get_financial_summary(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(is_analyst)
):
    """Analyst/Admin: Get a complete financial summary and analytics."""
    return crud.get_financial_summary(db, user_id=current_user.id)
