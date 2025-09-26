from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.application.abstractions.i_lead_repository import ILeadRepository
from src.application.domain.dto.lead import LeadCreateDTO, LeadDTO
from src.infrastructure.database.models import Lead
from uuid import uuid4
from src.application.contracts.i_logger import ILogger


class LeadRepository(ILeadRepository):
    def __init__(self, logger: ILogger | None = None) -> None:
        self._logger = logger
    async def create(self, session: AsyncSession, *, data: LeadCreateDTO) -> LeadDTO:
        if self._logger:
            self._logger.debug(
                f"Creating Lead with inn={data.inn}, email={data.email}"
            )

        model = Lead(
            id=uuid4(),
            inn=data.inn,
            organization_name=data.organization_name,
            last_name=data.last_name,
            first_name=data.first_name,
            patronymic=data.patronymic,
            email=data.email,
            telegram=data.telegram,
            phone_number=data.phone_number,
        )
        session.add(model)
        await session.flush()
        await session.refresh(model)
        if self._logger:
            self._logger.info(f"Lead created id={model.id}")
        return LeadDTO(
            id=model.id,
            inn=model.inn,
            organization_name=model.organization_name,
            last_name=model.last_name,
            first_name=model.first_name,
            patronymic=model.patronymic,
            email=model.email,
            telegram=model.telegram,
            phone_number=model.phone_number,
        )

    async def find_by_inn_and_email(self, session: AsyncSession, *, inn: str, email: str) -> LeadDTO | None:
        if self._logger:
            self._logger.debug(
                f"Searching Lead by inn={inn}, email={email}"
            )
        stmt = select(Lead).where(Lead.inn == inn, Lead.email == email)
        result = await session.execute(stmt)
        model = result.scalar_one_or_none()
        if model is None:
            if self._logger:
                self._logger.debug("Lead not found")
            return None
        if self._logger:
            self._logger.debug(f"Lead found id={model.id}")
        return LeadDTO(
            id=model.id,
            inn=model.inn,
            organization_name=model.organization_name,
            last_name=model.last_name,
            first_name=model.first_name,
            patronymic=model.patronymic,
            email=model.email,
            telegram=model.telegram,
            phone_number=model.phone_number,
        )


