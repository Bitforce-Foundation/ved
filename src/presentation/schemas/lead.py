from pydantic import BaseModel, EmailStr, Field
from pydantic import UUID4


class LeadCreate(BaseModel):
    inn: str = Field(min_length=10, max_length=12)
    organization_name: str = Field(min_length=1, max_length=255)
    last_name: str = Field(min_length=1, max_length=100)
    first_name: str = Field(min_length=1, max_length=100)
    patronymic: str | None = Field(default=None, max_length=100)
    email: EmailStr
    telegram: str | None = Field(default=None, max_length=64)
    phone_number: str | None = Field(default=None, max_length=32)


class LeadRead(BaseModel):
    id: UUID4
    inn: str
    organization_name: str
    last_name: str
    first_name: str
    patronymic: str | None
    email: EmailStr
    telegram: str | None
    phone_number: str | None


