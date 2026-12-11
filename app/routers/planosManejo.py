from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Body, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.schemas.schemas import PlanoManejoCreate, PlanoManejoResponse

from app.crud import planoManejo as crud
from app.database import get_database

router = APIRouter(prefix="/planos-manejo", tags=["Planos de Manejo"])


@router.post(
    "/", response_model=PlanoManejoResponse, status_code=status.HTTP_201_CREATED
)
async def criar_plano(
    plano: PlanoManejoCreate, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.criar(db, plano)


@router.get("/", response_model=list[PlanoManejoResponse])
async def listar_planos(
    skip: int = 0, limit: int = 10, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.listar(db, skip, limit)


@router.get("/filtro", response_model=list[PlanoManejoResponse])
async def filtrar_planos(
    possui_plano: Optional[bool] = None,
    uc_id: Optional[str] = None,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.filtrar(db, possui_plano, uc_id)


@router.get("/periodo-aprovacao", response_model=list[PlanoManejoResponse])
async def buscar_por_aprovacao(
    inicio: datetime, fim: datetime, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.buscar_por_periodo_aprovacao(db, inicio, fim)


@router.get("/periodo-revisao", response_model=list[PlanoManejoResponse])
async def buscar_por_revisao(
    inicio: datetime, fim: datetime, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.buscar_por_periodo_revisao(db, inicio, fim)


@router.get("/{id}", response_model=PlanoManejoResponse)
async def buscar_plano(id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    plano = await crud.buscar_por_id(db, id)
    if not plano:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plano de manejo não encontrado",
        )
    return plano


@router.patch("/{id}/uc-id", response_model=PlanoManejoResponse)
async def atualizar_unidadeConservacao_id(
    id: str,
    uc_id: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    plano = await crud.atualizar_uc_id(db, id, uc_id)
    if not plano:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plano de manejo não encontrado",
        )
    return plano


@router.patch("/{id}/possui-plano", response_model=PlanoManejoResponse)
async def atualizar_possui_plano(
    id: str,
    possui_plano: bool = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    plano = await crud.atualizar_possui_plano(db, id, possui_plano)
    if not plano:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plano de manejo não encontrado",
        )
    return plano


@router.patch("/{id}/processo-aprovacao", response_model=PlanoManejoResponse)
async def atualizar_processo_aprovacao(
    id: str,
    numero_processo_aprovacao: Optional[str] = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    plano = await crud.atualizar_processo_aprovacao(db, id, numero_processo_aprovacao)
    if not plano:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plano de manejo não encontrado",
        )
    return plano


@router.patch("/{id}/data-aprovacao", response_model=PlanoManejoResponse)
async def atualizar_data_aprovacao(
    id: str,
    data_portaria_aprovacao: Optional[datetime] = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    plano = await crud.atualizar_data_aprovacao(db, id, data_portaria_aprovacao)
    if not plano:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plano de manejo não encontrado",
        )
    return plano


@router.patch("/{id}/portaria-aprovacao", response_model=PlanoManejoResponse)
async def atualizar_portaria_aprovacao(
    id: str,
    portaria_aprovacao: Optional[str] = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    plano = await crud.atualizar_portaria_aprovacao(db, id, portaria_aprovacao)
    if not plano:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plano de manejo não encontrado",
        )
    return plano


@router.patch("/{id}/processo-revisao", response_model=PlanoManejoResponse)
async def atualizar_processo_revisao(
    id: str,
    numero_processo_revisao: Optional[str] = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    plano = await crud.atualizar_processo_revisao(db, id, numero_processo_revisao)
    if not plano:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plano de manejo não encontrado",
        )
    return plano


@router.patch("/{id}/data-revisao", response_model=PlanoManejoResponse)
async def atualizar_data_revisao(
    id: str,
    data_portaria_ultima_revisao: Optional[datetime] = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    plano = await crud.atualizar_data_revisao(db, id, data_portaria_ultima_revisao)
    if not plano:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plano de manejo não encontrado",
        )
    return plano
