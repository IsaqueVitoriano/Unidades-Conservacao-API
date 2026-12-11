from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.crud import estatistica as crud
from app.database import get_database

router = APIRouter(prefix="/estatisticas", tags=["Estatísticas"])


@router.get("/unidades-conservacao-por-bioma")
async def estatisticas_ucs_por_bioma(db: AsyncIOMotorDatabase = Depends(get_database)):
    return await crud.ucs_por_bioma(db)


@router.get("/planos-manejo")
async def estatisticas_planos_manejo(db: AsyncIOMotorDatabase = Depends(get_database)):
    return await crud.planos_manejo(db)


@router.get("/queimadas")
async def estatisticas_queimadas(db: AsyncIOMotorDatabase = Depends(get_database)):
    return await crud.queimadas(db)


@router.get("/monitoramentos-por-programa")
async def estatisticas_monitoramentos(db: AsyncIOMotorDatabase = Depends(get_database)):
    return await crud.monitoramentos_por_programa(db)


@router.get("/compensacoes-por-modalidade")
async def estatisticas_compensacoes(db: AsyncIOMotorDatabase = Depends(get_database)):
    return await crud.compensacoes_por_modalidade(db)


@router.get("/fauna-por-categoria")
async def estatisticas_fauna(db: AsyncIOMotorDatabase = Depends(get_database)):
    return await crud.fauna_por_categoria(db)
