from typing import Optional

from pydantic import BaseModel, Field


class UserModelResponse(BaseModel):
    id: str = Field(..., description="ID корисутвача")
    username: str = Field(..., description="Логін корисутвача", min_length=5)
    first_name: Optional[str] = Field(None, description="Ім'я")
    last_name: Optional[str] = Field(None, description="Призвіще")
    bio: Optional[str] = Field(None, description="Коротка інформація про себе")


class UserModel(BaseModel):
    password: str = Field(..., description="Пароль", min_length=6)
    username: str = Field(..., description="Логін корисутвача", min_length=5)
    first_name: Optional[str] = Field(None, description="Ім'я")
    last_name: Optional[str] = Field(None, description="Призвіще")
    bio: Optional[str] = Field(None, description="Коротка інформація про себе")