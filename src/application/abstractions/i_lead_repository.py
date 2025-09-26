from abc import ABC, abstractmethod
from sqlalchemy.ext.asyncio import AsyncSession
from src.application.domain.dto.lead import LeadCreateDTO, LeadDTO


class ILeadRepository(ABC):

    @abstractmethod
    async def create(self, session: AsyncSession, *, data: LeadCreateDTO) -> LeadDTO:
        raise NotImplementedError

    @abstractmethod
    async def find_by_inn_and_email(self, session: AsyncSession, *, inn: str, email: str) -> LeadDTO | None:
        raise NotImplementedError