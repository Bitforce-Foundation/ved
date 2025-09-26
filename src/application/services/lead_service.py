from collections.abc import AsyncIterator
from sqlalchemy.ext.asyncio import AsyncSession
from src.application.contracts.i_lead_service import ILeadService
from src.application.abstractions.i_lead_repository import ILeadRepository
from src.application.domain.dto.lead import LeadCreateDTO, LeadDTO
from src.application.domain.exceptions.lead import LeadAlreadyExistsError
from src.application.contracts.i_logger import ILogger


class LeadService(ILeadService):
    def __init__(self, *, repository: ILeadRepository, session_ctx: AsyncIterator[AsyncSession], logger: ILogger | None = None):
        self._repository = repository
        self._session_ctx = session_ctx
        self._logger = logger

    async def create_lead(self, data: LeadCreateDTO) -> LeadDTO:
        if self._logger:
            self._logger.info("LeadService.create_lead called")

        normalized = LeadCreateDTO(
            inn=data.inn.strip(),
            organization_name=data.organization_name.strip(),
            last_name=self._normalize_name(data.last_name),
            first_name=self._normalize_name(data.first_name),
            patronymic=self._normalize_name(data.patronymic) if data.patronymic else None,
            email=data.email.strip().lower(),
            telegram=data.telegram.strip() if data.telegram else None,
            phone_number=data.phone_number.strip() if data.phone_number else None,
        )
        async with self._session_ctx as session:
            if self._logger:
                self._logger.debug(f"Checking duplicates for inn={normalized.inn}, email={normalized.email}")
            existing = await self._repository.find_by_inn_and_email(session, inn=normalized.inn, email=normalized.email)
            if existing is not None:
                if self._logger:
                    self._logger.warning("Lead already exists")
                raise LeadAlreadyExistsError
            created = await self._repository.create(session, data=normalized)
            await session.commit()
            if self._logger:
                self._logger.info(f"Lead created id={created.id}")
            return created

    def _normalize_name(self, name: str) -> str:
        value = name.strip()
        if not value:
            return value
        return value.capitalize()


