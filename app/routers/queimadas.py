from typing import Optional
from fastapi import APIRouter, Body, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from pyobjectID import PyObjectId

from app.crud import queimada as crud
from app.database import get_database
from app.models.models import Queimada

router = APIRouter(prefix="/queimadas", tags=["Queimadas"])


@router.post("/", response_model=Queimada, status_code=status.HTTP_201_CREATED)
async def criar_queimada(queimada: Queimada, db: AsyncIOMotorDatabase = Depends(get_database)):
    return await crud.criar(db, queimada)


@router.get("/", response_model=list[Queimada])
async def listar_queimadas(
    skip: int = 0, limit: int = 50, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.listar(db, skip, limit)


@router.get("/filtro", response_model=list[Queimada])
async def filtrar_queimadas(
    incendio_min: Optional[float] = None,
    manejo_min: Optional[float] = None,
    indigenas_isolados: Optional[bool] = None,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.filtrar(db, incendio_min, manejo_min, indigenas_isolados)


@router.get("/{id}", response_model=Queimada)
async def buscar_queimada(id: PyObjectId, db: AsyncIOMotorDatabase = Depends(get_database)):
    queimada = await crud.buscar_por_id(db, id)
    if not queimada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Registro de queimada não encontrado"
        )
    return queimada


@router.patch("/{id}/uc-id", response_model=Queimada)
async def atualizar_unidadeConservacao_id(
    id: PyObjectId,
    uc_id: PyObjectId = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    queimada = await crud.atualizar_uc_id(db, id, uc_id)
    if not queimada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Registro de queimada não encontrado"
        )
    return queimada


@router.patch("/{id}/aceiro", response_model=Queimada)
async def atualizar_aceiro(
    id: PyObjectId,
    aceiro_ha: float = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    queimada = await crud.atualizar_aceiro(db, id, aceiro_ha)
    if not queimada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Registro de queimada não encontrado"
        )
    return queimada


@router.patch("/{id}/queima-prescrita", response_model=Queimada)
async def atualizar_queima_prescrita(
    id: PyObjectId,
    queima_prescrita_ha: float = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    queimada = await crud.atualizar_queima_prescrita(db, id, queima_prescrita_ha)
    if not queimada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Registro de queimada não encontrado"
        )
    return queimada


@router.patch("/{id}/queima-controlada", response_model=Queimada)
async def atualizar_queima_controlada(
    id: PyObjectId,
    queima_controlada_ha: float = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    queimada = await crud.atualizar_queima_controlada(db, id, queima_controlada_ha)
    if not queimada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Registro de queimada não encontrado"
        )
    return queimada


@router.patch("/{id}/total-manejo", response_model=Queimada)
async def atualizar_total_manejo(
    id: PyObjectId,
    total_manejo_ha: float = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    queimada = await crud.atualizar_total_manejo(db, id, total_manejo_ha)
    if not queimada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Registro de queimada não encontrado"
        )
    return queimada


@router.patch("/{id}/total-incendio", response_model=Queimada)
async def atualizar_total_incendio(
    id: PyObjectId,
    total_incendio_ha: float = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    queimada = await crud.atualizar_total_incendio(db, id, total_incendio_ha)
    if not queimada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Registro de queimada não encontrado"
        )
    return queimada


@router.patch("/{id}/indigenas-isolados", response_model=Queimada)
async def atualizar_indigenas_isolados(
    id: PyObjectId,
    presenca_indigenas_isolados: int = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    queimada = await crud.atualizar_indigenas_isolados(db, id, presenca_indigenas_isolados)
    if not queimada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Registro de queimada não encontrado"
        )
    return queimada