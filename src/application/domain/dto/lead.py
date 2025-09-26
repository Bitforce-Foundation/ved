from dataclasses import dataclass
from uuid import UUID


@dataclass(slots=True)
class LeadCreateDTO:
    inn: str
    organization_name: str
    last_name: str
    first_name: str
    patronymic: str | None
    email: str
    telegram: str | None = None
    phone_number: str | None = None


@dataclass(slots=True)
class LeadDTO:
    id: UUID
    inn: str
    organization_name: str
    last_name: str
    first_name: str
    patronymic: str | None
    email: str
    telegram: str | None
    phone_number: str | None