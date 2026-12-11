from typing import Optional
from fastapi import APIRouter, Body, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.schemas.schemas import MonitoramentoCreate, MonitoramentoResponse
from app.crud import monitoramento as crud
from app.database import get_database

router = APIRouter(prefix="/monitoramentos", tags=["Monitoramentos"])


@router.post(
    "/", response_model=MonitoramentoResponse, status_code=status.HTTP_201_CREATED
)
async def criar_monitoramento(
    monitoramento: MonitoramentoCreate, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.criar(db, monitoramento)


@router.get("/", response_model=list[MonitoramentoResponse])
async def listar_monitoramentos(
    skip: int = 0, limit: int = 10, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.listar(db, skip, limit)


@router.get("/filtro", response_model=list[MonitoramentoResponse])
async def filtrar_monitoramentos(
    coordenacao: Optional[str] = None,
    programa: Optional[str] = None,
    projeto: Optional[str] = None,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.filtrar(db, coordenacao, programa, projeto)


@router.get("/{id}", response_model=MonitoramentoResponse)
async def buscar_monitoramento(
    id: str, db: AsyncIOMotorDatabase = Depends(get_database)
):
    monitoramento = await crud.buscar_por_id(db, id)
    if not monitoramento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Monitoramento não encontrado"
        )
    return monitoramento


@router.patch("/{id}/uc-id", response_model=MonitoramentoResponse)
async def atualizar_unidadeConservacao_id(
    id: str,
    uc_id: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    monitoramento = await crud.atualizar_uc_id(db, id, uc_id)
    if not monitoramento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Monitoramento não encontrado"
        )
    return monitoramento


@router.patch("/{id}/coordenacao-regional", response_model=MonitoramentoResponse)
async def atualizar_coordenacao(
    id: str,
    coordenacao_regional_icmbio: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    monitoramento = await crud.atualizar_coordenacao_regional(
        db, id, coordenacao_regional_icmbio
    )
    if not monitoramento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Monitoramento não encontrado"
        )
    return monitoramento


@router.patch("/{id}/programa-monitora", response_model=MonitoramentoResponse)
async def atualizar_programa(
    id: str,
    programa_monitora: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    monitoramento = await crud.atualizar_programa_monitora(db, id, programa_monitora)
    if not monitoramento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Monitoramento não encontrado"
        )
    return monitoramento


@router.patch("/{id}/projetos-especiais", response_model=MonitoramentoResponse)
async def atualizar_projetos(
    id: str,
    projetos_especiais: list[str] = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    monitoramento = await crud.atualizar_projetos_especiais(db, id, projetos_especiais)
    if not monitoramento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Monitoramento não encontrado"
        )
    return monitoramento


@router.patch("/{id}/subprograma-terrestre", response_model=MonitoramentoResponse)
async def atualizar_subprograma(
    id: str,
    subprograma_terrestre: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    monitoramento = await crud.atualizar_subprograma_terrestre(
        db, id, subprograma_terrestre
    )
    if not monitoramento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Monitoramento não encontrado"
        )
    return monitoramento


@router.patch("/{id}/componente-florestal", response_model=MonitoramentoResponse)
async def atualizar_componente_florestal(
    id: str,
    componente_florestal_alvo_global: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    monitoramento = await crud.atualizar_componente_florestal(
        db, id, componente_florestal_alvo_global
    )
    if not monitoramento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Monitoramento não encontrado"
        )
    return monitoramento


@router.patch("/{id}/componente-campestre", response_model=MonitoramentoResponse)
async def atualizar_componente_campestre(
    id: str,
    componente_campestre_savanico: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    monitoramento = await crud.atualizar_componente_campestre(
        db, id, componente_campestre_savanico
    )
    if not monitoramento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Monitoramento não encontrado"
        )
    return monitoramento
