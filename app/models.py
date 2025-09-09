from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional

class UserIn(BaseModel):
    name: str = Field(..., min_length=2, max_length=80)
    email: EmailStr
    age: int = Field(..., ge=0)
    is_active: bool = True

    model_config = ConfigDict(from_attributes=True)

class User(UserIn):
    id: Optional[str] = Field(default=None, alias="_id")

    def model_dump(self, **kwargs):
        data = super().model_dump(**kwargs)
        if "id" in data and data["id"] is not None:
            data["id"] = str(data["id"])
        return data