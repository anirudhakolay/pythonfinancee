from fastapi import Header, HTTPException, Depends, status
from typing import Optional
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, crud

def get_current_user_role(
    x_user_id: int = Header(..., description="The ID of the user (for simplified auth)"),
    db: Session = Depends(get_db)
):
    user = crud.get_user(db, user_id=x_user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid User ID"
        )
    return user

class RoleChecker:
    def __init__(self, allowed_roles: list[models.UserRole]):
        self.allowed_roles = allowed_roles

    def __call__(self, user: models.User = Depends(get_current_user_role)):
        if user.role not in self.allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Operation not permitted for role: {user.role.value}"
            )
        return user

# Role Dependencies
is_viewer = RoleChecker([models.UserRole.VIEWER, models.UserRole.ANALYST, models.UserRole.ADMIN])
is_analyst = RoleChecker([models.UserRole.ANALYST, models.UserRole.ADMIN])
is_admin = RoleChecker([models.UserRole.ADMIN])
