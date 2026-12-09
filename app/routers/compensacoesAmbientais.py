from typing import Optional
from fastapi import APIRouter, Body, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from pyobjectID import PyObjectId

from app.crud import compensacaoAmbiental as crud
from app.database import get_database
from app.models.models import CompensacaoAmbiental, ValoresFinanceiros

router = APIRouter(prefix="/compensacoes-ambientais", tags=["Compensações Ambientais"])


@router.post("/", response_model=CompensacaoAmbiental, status_code=status.HTTP_201_CREATED)
async def criar_compensacao(
    compensacao: CompensacaoAmbiental, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.criar(db, compensacao)


@router.get("/", response_model=list[CompensacaoAmbiental])
async def listar_compensacoes(
    skip: int = 0, limit: int = 50, db: AsyncIOMotorDatabase = Depends(get_database)
):
    return await crud.listar(db, skip, limit)


@router.get("/filtro", response_model=list[CompensacaoAmbiental])
async def filtrar_compensacoes(
    modalidade: Optional[str] = None,
    empreendedor: Optional[str] = None,
    destinado_min: Optional[float] = None,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await crud.filtrar(db, modalidade, empreendedor, destinado_min)


@router.get("/{id}", response_model=CompensacaoAmbiental)
async def buscar_compensacao(id: PyObjectId, db: AsyncIOMotorDatabase = Depends(get_database)):
    compensacao = await crud.buscar_por_id(db, id)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao


@router.patch("/{id}/uc-id", response_model=CompensacaoAmbiental)
async def atualizar_unidadeConservacao_id(
    id: PyObjectId,
    uc_id: PyObjectId = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_uc_id(db, id, uc_id)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao


@router.patch("/{id}/acao", response_model=CompensacaoAmbiental)
async def atualizar_acao(
    id: PyObjectId,
    acao: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_acao(db, id, acao)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao


@router.patch("/{id}/modalidade", response_model=CompensacaoAmbiental)
async def atualizar_modalidade(
    id: PyObjectId,
    modalidade: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_modalidade(db, id, modalidade)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao


@router.patch("/{id}/tipologia", response_model=CompensacaoAmbiental)
async def atualizar_tipologia(
    id: PyObjectId,
    tipologia: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_tipologia(db, id, tipologia)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao


@router.patch("/{id}/orgao-licenciador", response_model=CompensacaoAmbiental)
async def atualizar_orgao_licenciador(
    id: PyObjectId,
    orgao_licenciador: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_orgao_licenciador(db, id, orgao_licenciador)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao


@router.patch("/{id}/empreendedor", response_model=CompensacaoAmbiental)
async def atualizar_empreendedor(
    id: PyObjectId,
    empreendedor: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_empreendedor(db, id, empreendedor)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao


@router.patch("/{id}/empreendimento", response_model=CompensacaoAmbiental)
async def atualizar_empreendimento(
    id: PyObjectId,
    empreendimento: str = Body(..., embed=True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_empreendimento(db, id, empreendimento)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao


@router.patch("/{id}/valores-financeiros", response_model=CompensacaoAmbiental)
async def atualizar_valores_financeiros(
    id: PyObjectId,
    valores_financeiros: ValoresFinanceiros,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    compensacao = await crud.atualizar_valores_financeiros(db, id, valores_financeiros)
    if not compensacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Compensação ambiental não encontrada"
        )
    return compensacao