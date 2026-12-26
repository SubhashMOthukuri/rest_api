from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field, ConfigDict

class UserCreateRequest(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

class UserCreateResponse(BaseModel):
    id: UUID
    name: str
    email : EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)