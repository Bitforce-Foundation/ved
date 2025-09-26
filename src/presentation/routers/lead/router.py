from fastapi import APIRouter, Depends, HTTPException, status
from src.presentation.schemas.lead import LeadCreate, LeadRead
from src.application.domain.dto.lead import LeadCreateDTO
from src.application.contracts.i_lead_service import ILeadService
from src.application.services.lead_service import LeadService
from src.infrastructure.database.repositories.lead_repository import LeadRepository
from src.infrastructure.database.context import get_async_session
from src.application.domain.exceptions.lead import LeadAlreadyExistsError
from src.infrastructure.logger import logger, get_logger


router = APIRouter(prefix="/leads", tags=["leads"])


def get_lead_service(session_ctx = Depends(get_async_session), log = Depends(get_logger)) -> ILeadService:
    repository = LeadRepository(logger=log)
    return LeadService(repository=repository, session_ctx=session_ctx, logger=log)


@router.post("/", response_model=LeadRead, status_code=status.HTTP_201_CREATED)
async def create_lead(
    payload: LeadCreate,
    service: ILeadService = Depends(get_lead_service),
):
    try:
        logger.new_trace_id()
        logger.info("POST /leads received")
        dto = LeadCreateDTO(
            inn=payload.inn,
            organization_name=payload.organization_name,
            last_name=payload.last_name,
            first_name=payload.first_name,
            patronymic=payload.patronymic,
            email=str(payload.email),
            telegram=payload.telegram,
            phone_number=payload.phone_number,
        )
        created = await service.create_lead(dto)
        return created
    except LeadAlreadyExistsError:
        logger.warning("Lead already exists (409)")
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Lead already exists")


