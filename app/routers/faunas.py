from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Body, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.schemas.schemas import FaunaCreate, FaunaResponse
from app.crud import fauna as crud
from app.database import get_database

router = APIRouter(prefix="/faunas", tags=["Fauna"])


@router.post("/", response_model=FaunaResponse, status_code=status.HTTP_201_CREATED)
async def criar_fauna(
    fauna: FaunaCreate, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.criar(db, fauna)


@router.get("/", response_model=list[FaunaResponse])
async def listar_faunas(
    skip: int = 0, limit: int = 10, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.listar(db, skip, limit)


@router.get("/filtro", response_model=list[FaunaResponse])
async def filtrar_faunas(
    grupo: Optional[str] = None,
    categoria: Optional[str] = None,
    bioma: Optional[str] = None,
    lista_oficial: Optional[bool] = None,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.filtrar(db, grupo, categoria, bioma, lista_oficial)


@router.get("/periodo-validacao", response_model=list[FaunaResponse])
async def buscar_por_validacao(
    inicio: datetime, fim: datetime, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.buscar_por_periodo_validacao(db, inicio, fim)


@router.get("/{id}", response_model=FaunaResponse)
async def buscar_fauna(id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    fauna = await crud.buscar_por_id(db, id)
    if not fauna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de fauna não encontrado",
        )
    return fauna


@router.patch("/{id}/ucs-ids", response_model=FaunaResponse)
async def atualizar_unidadeConservacao_ids(
    id: str,
    ucs_ids: list[str] = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    fauna = await crud.atualizar_ucs_ids(db, id, ucs_ids)
    if not fauna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de fauna não encontrado",
        )
    return fauna


@router.patch("/{id}/taxon", response_model=FaunaResponse)
async def atualizar_taxon(
    id: str,
    taxon: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    fauna = await crud.atualizar_taxon(db, id, taxon)
    if not fauna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de fauna não encontrado",
        )
    return fauna


@router.patch("/{id}/grupo", response_model=FaunaResponse)
async def atualizar_grupo(
    id: str,
    grupo_avaliado: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    fauna = await crud.atualizar_grupo(db, id, grupo_avaliado)
    if not fauna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de fauna não encontrado",
        )
    return fauna


@router.patch("/{id}/categoria", response_model=FaunaResponse)
async def atualizar_categoria(
    id: str,
    categoria_validacao: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    fauna = await crud.atualizar_categoria(db, id, categoria_validacao)
    if not fauna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de fauna não encontrado",
        )
    return fauna


@router.patch("/{id}/data-validacao", response_model=FaunaResponse)
async def atualizar_data_validacao(
    id: str,
    data_validacao: datetime = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    fauna = await crud.atualizar_data_validacao(db, id, data_validacao)
    if not fauna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de fauna não encontrado",
        )
    return fauna


@router.patch("/{id}/lista-oficial", response_model=FaunaResponse)
async def atualizar_lista_oficial(
    id: str,
    presente_lista_oficial: bool = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    fauna = await crud.atualizar_lista_oficial(db, id, presente_lista_oficial)
    if not fauna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de fauna não encontrado",
        )
    return fauna


@router.patch("/{id}/biomas", response_model=FaunaResponse)
async def atualizar_biomas(
    id: str,
    biomas_ocorrencia: list[str] = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    fauna = await crud.atualizar_biomas(db, id, biomas_ocorrencia)
    if not fauna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de fauna não encontrado",
        )
    return fauna
