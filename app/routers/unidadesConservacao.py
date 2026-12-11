from typing import Optional
from fastapi import APIRouter, Body, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.schemas.schemas import UnidadeConservacaoCreate, UnidadeConservacaoResponse

from app.crud import unidadeConservacao as crud
from app.database import get_database
from app.models.models import (
    AtoCriacao,
    CategoriaManejo,
    Localizacao,
)

router = APIRouter(prefix="/unidades-conservacao", tags=["Unidades de Conservação"])


@router.post(
    "/", response_model=UnidadeConservacaoResponse, status_code=status.HTTP_201_CREATED
)
async def criar_unidade_conservacao(
    uc: UnidadeConservacaoCreate, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.criar(db, uc)


@router.get("/", response_model=list[UnidadeConservacaoResponse])
async def listar_unidades_conservacao(
    skip: int = 0, limit: int = 10, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.listar(db, skip, limit)


@router.get("/filtro", response_model=list[UnidadeConservacaoResponse])
async def filtrar_unidades_conservacao(
    bioma: Optional[str] = None,
    uf: Optional[str] = None,
    esfera: Optional[str] = None,
    area_min: Optional[float] = None,
    area_max: Optional[float] = None,
    ano_min: Optional[int] = None,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.filtrar(db, bioma, uf, esfera, area_min, area_max, ano_min)


@router.get("/{id}", response_model=UnidadeConservacaoResponse)
async def buscar_unidade_conservacao(
    id: str, db: AsyncIOMotorDatabase = Depends(get_database)
):
    unidadeConservacao = await crud.buscar_por_id(db, id)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch(
    "/{id}/codigo-unidade-conservacao", response_model=UnidadeConservacaoResponse
)
async def atualizar_codigo_unidade_conservacao(
    id: str,
    codigo_cnuc: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_codigo_cnuc(db, id, codigo_cnuc)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/nome", response_model=UnidadeConservacaoResponse)
async def atualizar_nome(
    id: str,
    nome: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_nome(db, id, nome)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/esfera-administrativa", response_model=UnidadeConservacaoResponse)
async def atualizar_esfera(
    id: str,
    esfera_administrativa: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_esfera(db, id, esfera_administrativa)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/categoria-manejo", response_model=UnidadeConservacaoResponse)
async def atualizar_categoria_manejo(
    id: str,
    categoria_manejo: CategoriaManejo,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_categoria_manejo(db, id, categoria_manejo)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/ato-criacao", response_model=UnidadeConservacaoResponse)
async def atualizar_ato_criacao(
    id: str,
    ato_criacao: AtoCriacao,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_ato_criacao(db, id, ato_criacao)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/area-estimada", response_model=UnidadeConservacaoResponse)
async def atualizar_area(
    id: str,
    area_estimada_ha: float = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_area(db, id, area_estimada_ha)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/localizacao", response_model=UnidadeConservacaoResponse)
async def atualizar_localizacao(
    id: str,
    localizacao: Localizacao,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_localizacao(db, id, localizacao)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/bioma", response_model=UnidadeConservacaoResponse)
async def atualizar_bioma(
    id: str,
    bioma_declarado: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_bioma(db, id, bioma_declarado)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/orgao-gestor", response_model=UnidadeConservacaoResponse)
async def atualizar_orgao_gestor(
    id: str,
    orgao_gestor: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_orgao_gestor(db, id, orgao_gestor)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/nucleo-gestao", response_model=UnidadeConservacaoResponse)
async def atualizar_nucleo_gestao(
    id: str,
    nucleo_gestao_integrada: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_nucleo_gestao(
        db, id, nucleo_gestao_integrada
    )
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/gerencia-regional", response_model=UnidadeConservacaoResponse)
async def atualizar_gerencia_regional(
    id: str,
    gerencia_regional: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_gerencia_regional(
        db, id, gerencia_regional
    )
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao


@router.patch("/{id}/reserva-biosfera", response_model=UnidadeConservacaoResponse)
async def atualizar_reserva_biosfera(
    id: str,
    reserva_biosfera: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    unidadeConservacao = await crud.atualizar_reserva_biosfera(db, id, reserva_biosfera)
    if not unidadeConservacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="UNIDADE DE CONSERVACAO não encontrada",
        )
    return unidadeConservacao
