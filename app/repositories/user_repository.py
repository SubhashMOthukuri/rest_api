from uuid import UUID

from sqlalchemy.orm import Session
from app.model.user import User

class UserRepository():
    def __init__(self, db: Session):
        self.db = db

    def create(self, name: str, email: str):
        user = User(name = name,
                    email= email,
                    )
        self.db.add(user)
        self.db.flush()
        return user

    def delete(self, user_id: UUID) -> bool:
        user = self.db.get(User, user_id)
        if user is None:
            return False

        self.db.delete(user)
        return True