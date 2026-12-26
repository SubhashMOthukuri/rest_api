from uuid import UUID
from typing import Any

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.schema.user import (
    UserCreateRequest,
    UserCreateResponse
)

from app.service.user_service import UserService
from app.auth.authentication import require_authenticated_user
from app.auth.authorization import require_role


router = APIRouter()


@router.post(
    "/v1/users",
    response_model=UserCreateResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    request: UserCreateRequest,
    db: Session = Depends(get_db),
    authenticated_user: dict[str, Any] = Depends(require_authenticated_user),
):

    service = UserService(db)

    try:

        user = service.create_user(request)

        db.commit()
        db.refresh(user)

        return user

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="User already exists."
        )

    except Exception:

        db.rollback()
        raise


@router.delete("/v1/users/{user_id}")
def delete_user(
    user_id: UUID,
    db: Session = Depends(get_db),
    authenticated_user: dict[str, Any] = Depends(require_role("admin")),
):
    service = UserService(db)

    try:
        if not service.delete_user(user_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found.",
            )

        db.commit()
        return {"message": "User deleted successfully"}
    except Exception:
        db.rollback()
        raise