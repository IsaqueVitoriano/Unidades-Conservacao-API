from typing import Optional
from fastapi import APIRouter, Body, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.schemas.schemas import (
    CompensacaoAmbientalCreate,
    CompensacaoAmbientalResponse,
)
from app.crud import compensacaoAmbiental as crud
from app.database import get_database
from app.models.models import ValoresFinanceiros

router = APIRouter(prefix="/compensacoes-ambientais", tags=["Compensações Ambientais"])


@router.post(
    "/",
    response_model=CompensacaoAmbientalResponse,
    status_code=status.HTTP_201_CREATED,
)
async def criar_compensacao(
    compensacao: CompensacaoAmbientalCreate,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.criar(db, compensacao)


@router.get("/", response_model=list[CompensacaoAmbientalResponse])
async def listar_compensacoes(
    skip: int = 0, limit: int = 10, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.listar(db, skip, limit)


@router.get("/filtro", response_model=list[CompensacaoAmbientalResponse])
async def filtrar_compensacoes(
    modalidade: Optional[str] = None,
    empreendedor: Optional[str] = None,
    destinado_min: Optional[float] = None,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.filtrar(db, modalidade, empreendedor, destinado_min)


@router.get("/{id}", response_model=CompensacaoAmbientalResponse)
async def buscar_compensacao(id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    compensacao = await crud.buscar_por_id(db, id)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao


@router.patch("/{id}/uc-id", response_model=CompensacaoAmbientalResponse)
async def atualizar_unidadeConservacao_id(
    id: str,
    uc_id: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_uc_id(db, id, uc_id)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao


@router.patch("/{id}/acao", response_model=CompensacaoAmbientalResponse)
async def atualizar_acao(
    id: str,
    acao: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_acao(db, id, acao)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao


@router.patch("/{id}/modalidade", response_model=CompensacaoAmbientalResponse)
async def atualizar_modalidade(
    id: str,
    modalidade: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_modalidade(db, id, modalidade)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao


@router.patch("/{id}/tipologia", response_model=CompensacaoAmbientalResponse)
async def atualizar_tipologia(
    id: str,
    tipologia: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_tipologia(db, id, tipologia)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao


@router.patch("/{id}/orgao-licenciador", response_model=CompensacaoAmbientalResponse)
async def atualizar_orgao_licenciador(
    id: str,
    orgao_licenciador: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_orgao_licenciador(db, id, orgao_licenciador)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao


@router.patch("/{id}/empreendedor", response_model=CompensacaoAmbientalResponse)
async def atualizar_empreendedor(
    id: str,
    empreendedor: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_empreendedor(db, id, empreendedor)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao


@router.patch("/{id}/empreendimento", response_model=CompensacaoAmbientalResponse)
async def atualizar_empreendimento(
    id: str,
    empreendimento: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_empreendimento(db, id, empreendimento)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao


@router.patch("/{id}/valores-financeiros", response_model=CompensacaoAmbientalResponse)
async def atualizar_valores_financeiros(
    id: str,
    valores_financeiros: ValoresFinanceiros,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_valores_financeiros(db, id, valores_financeiros)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compensação ambiental não encontrada",
        )
    return compensacao
