from abc import ABC, abstractmethod
from src.application.domain.dto.lead import LeadCreateDTO, LeadDTO


class ILeadService(ABC):

    @abstractmethod
    async def create_lead(self, data: LeadCreateDTO) -> LeadDTO:
        raise NotImplementedError

