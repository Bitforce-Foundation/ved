from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.infrastructure.utils.loop_policy import setup_event_loop_policy
from src.presentation.routers.lead.router import router as leads_router


setup_event_loop_policy()


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(title="VED API", lifespan=lifespan)

app.include_router(leads_router)
