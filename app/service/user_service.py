from uuid import UUID

from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository

class UserService():
    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def create_user(self, request):
        return self.repository.create(
            name = request.name,
            email=str(request.email).lower()
        )

    def delete_user(self, user_id: UUID) -> bool:
        return self.repository.delete(user_id)