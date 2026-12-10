from contextlib import asynccontextmanager
import logging
from fastapi import FastAPI

from config.config import get_settings
from app.database import connect_mongo_db, close_mongo_db
from config.logging_config import setup_logging

from app.routers import (
    unidadesConservacao,
    compensacoesAmbientais,
    faunas,
    monitoramentos,
    planosManejo,
    queimadas,
    estatisticas,
    visualizacoes,
)

settings = get_settings()
setup_logging(environment=settings.ENVIRONMENT)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_mongo_db()
    yield
    await close_mongo_db()


app = FastAPI(
    title="Unidade Conservacao",
    description="API para Unidades de conservacao",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(unidadesConservacao.router)
app.include_router(compensacoesAmbientais.router)
app.include_router(faunas.router)
app.include_router(monitoramentos.router)
app.include_router(planosManejo.router)
app.include_router(queimadas.router)
app.include_router(estatisticas.router)
app.include_router(visualizacoes.router)
