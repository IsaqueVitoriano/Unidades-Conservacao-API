from typing import Optional, Any
from fastapi import APIRouter, Depends, Query
from fastapi.responses import Response
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.crud import estatistica as crud
from app.database import get_database
from app.schemas.schemas import UnidadeConservacaoResponse
from app.services import visualizacoesService

router = APIRouter(prefix="/visualizacoes", tags=["Visualizações"])


@router.get("/maiores-ucs", response_model=list[UnidadeConservacaoResponse])
async def listar_ranking_maiores_ucs(
    bioma: Optional[str] = None,
    uf: Optional[str] = None,
    area_min: float = Query(default=0.0, ge=0),
    area_max: Optional[float] = Query(default=None, gt=0),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: AsyncIOMotorDatabase = Depends(get_database),
) -> list[dict[str, Any]]:
    return await crud.ranking_maiores_ucs(
        db, bioma, uf, area_min, area_max, skip, limit
    )


@router.get("/maiores-ucs/grafico")
async def imagem_ranking_maiores_ucs(
    bioma: Optional[str] = None,
    uf: Optional[str] = None,
    area_min: float = Query(default=0.0, ge=0),
    area_max: Optional[float] = Query(default=None, gt=0),
    limit: int = Query(default=10, ge=1, le=20),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    dados = await crud.ranking_maiores_ucs(db, bioma, uf, area_min, area_max, 0, limit)
    png = visualizacoesService.grafico_ranking_maiores_ucs(dados)
    return Response(content=png, media_type="image/png")


@router.get("/alerta-incendios")
async def listar_alerta_incendios(
    limite_incendio_ha: float = Query(default=1000.0, ge=0),
    limit: int = Query(default=10, ge=1, le=50),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.alerta_critico_incendios(db, limite_incendio_ha, limit)


@router.get("/alerta-incendios/grafico")
async def imagem_alerta_incendios(
    limite_incendio_ha: float = Query(default=1000.0, ge=0),
    limit: int = Query(default=10, ge=1, le=20),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    dados = await crud.alerta_critico_incendios(db, limite_incendio_ha, limit)
    png = visualizacoesService.grafico_alerta_critico_incendios(dados)
    return Response(content=png, media_type="image/png")


@router.get("/queimadas-por-bioma")
async def listar_queimadas_por_bioma(db: AsyncIOMotorDatabase = Depends(get_database)):
    return await crud.queimadas_por_bioma(db)


@router.get("/queimadas-por-bioma/grafico")
async def imagem_queimadas_por_bioma(db: AsyncIOMotorDatabase = Depends(get_database)):
    dados = await crud.queimadas_por_bioma(db)
    png = visualizacoesService.grafico_queimadas_por_bioma(dados)
    return Response(content=png, media_type="image/png")


@router.get("/biodiversidade-ameacada", response_model=list[dict])
async def listar_biodiversidade_ameacada(
    limit: int = Query(default=10, ge=1, le=50),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.ranking_biodiversidade_ameacada_por_uc(db, limit)


@router.get("/biodiversidade-ameacada/grafico")
async def imagem_biodiversidade_ameacada(
    limit: int = Query(default=10, ge=1, le=20),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    dados = await crud.ranking_biodiversidade_ameacada_por_uc(db, limit)
    png = visualizacoesService.grafico_biodiversidade_ameacada(dados)
    return Response(content=png, media_type="image/png")
