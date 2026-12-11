import logging
from typing import Any, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument

from app.models.models import (
    AtoCriacao,
    CategoriaManejo,
    Localizacao,
    UnidadeConservacao,
)
from app.schemas.schemas import UnidadeConservacaoCreate
from app.utils.visualizacoesUtils import preencher_nulos

COLLECTION = UnidadeConservacao.collection_name

logger = logging.getLogger(__name__)


async def criar(db: AsyncIOMotorDatabase, uc: UnidadeConservacaoCreate):
    uc_dict = uc.to_mongo()
    uc_dict.pop("_id", None)
    resultado = await db[COLLECTION].insert_one(uc_dict)

    logger.info(
        "Registrando nova unidade de conservacao com id=%s", resultado.inserted_id
    )
    doc = await db[COLLECTION].find_one({"_id": resultado.inserted_id})
    return preencher_nulos(doc)


async def listar(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50):
    logger.info("Listando %d unidades de conservacao", limit)
    docs = await db[COLLECTION].find().skip(skip).limit(limit).to_list(length=limit)
    return preencher_nulos(docs)


async def buscar_por_id(db: AsyncIOMotorDatabase, id: str):
    logger.info("Buscando unidade de conservacao com id=%s", id)
    doc = await db[COLLECTION].find_one({"_id": ObjectId(id)})
    return preencher_nulos(doc)


async def filtrar(
    db: AsyncIOMotorDatabase,
    bioma: Optional[str] = None,
    uf: Optional[str] = None,
    esfera: Optional[str] = None,
    area_min: Optional[float] = None,
    area_max: Optional[float] = None,
    ano_min: Optional[int] = None,
):
    filtro: dict[str, Any] = {}
    if bioma:
        filtro["bioma_declarado"] = {"$regex": bioma, "$options": "i"}
    if uf:
        filtro["localizacao.ufs"] = {"$in": [uf.upper()]}
    if esfera:
        filtro["esfera_administrativa"] = {"$regex": esfera, "$options": "i"}
    if area_min is not None or area_max is not None:
        filtro["area_estimada_ha"] = {}
        if area_min is not None:
            filtro["area_estimada_ha"]["$gte"] = area_min
        if area_max is not None:
            filtro["area_estimada_ha"]["$lte"] = area_max
    if ano_min is not None:
        filtro["ato_criacao.ano"] = {"$gte": ano_min}

    logger.info(
        "Filtrando unidades de conservacao com base nos criterios: %s, %s, %s, %s, %s, %s",
        (bioma or "").strip(),
        (uf or "").strip(),
        (esfera or "").strip(),
        area_min if area_min is not None else "",
        area_max if area_max is not None else "",
        ano_min if ano_min is not None else "",
    )
    docs = await db[COLLECTION].find(filtro).to_list(length=100)
    return preencher_nulos(docs)


async def atualizar_codigo_cnuc(db: AsyncIOMotorDatabase, id: str, codigo_cnuc: str):
    logger.info("Atualizando codigo CNUC da unidade de conservacao de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"codigo_cnuc": codigo_cnuc}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_nome(db: AsyncIOMotorDatabase, id: str, nome: str):
    logger.info("Atualizando nome da unidade de conservacao de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"nome": nome}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_esfera(db: AsyncIOMotorDatabase, id: str, esfera: str):
    logger.info(
        "Atualizando esfera administrativa da unidade de conservacao de id=%s", id
    )
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"esfera_administrativa": esfera}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_categoria_manejo(
    db: AsyncIOMotorDatabase, id: str, categoria: CategoriaManejo
):
    logger.info(
        "Atualizando categoria de manejo da unidade de conservacao de id=%s", id
    )
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"categoria_manejo": categoria.model_dump()}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_ato_criacao(db: AsyncIOMotorDatabase, id: str, ato: AtoCriacao):
    logger.info("Atualizando ato de criacao da unidade de conservacao de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"ato_criacao": ato.model_dump()}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_area(db: AsyncIOMotorDatabase, id: str, area_ha: float):
    logger.info("Atualizando area estimada da unidade de conservacao de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"area_estimada_ha": area_ha}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_localizacao(
    db: AsyncIOMotorDatabase, id: str, localizacao: Localizacao
):
    logger.info("Atualizando localizacao da unidade de conservacao de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"localizacao": localizacao.model_dump()}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_bioma(db: AsyncIOMotorDatabase, id: str, bioma: str):
    logger.info("Atualizando bioma declarado da unidade de conservacao de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"bioma_declarado": bioma}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_orgao_gestor(db: AsyncIOMotorDatabase, id: str, orgao: str):
    logger.info("Atualizando orgao gestor da unidade de conservacao de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"orgao_gestor": orgao}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_nucleo_gestao(db: AsyncIOMotorDatabase, id: str, nucleo: str):
    logger.info(
        "Atualizando nucleo de gestao integrada da unidade de conservacao de id=%s", id
    )
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"nucleo_gestao_integrada": nucleo}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_gerencia_regional(db: AsyncIOMotorDatabase, id: str, gerencia: str):
    logger.info("Atualizando gerencia regional da unidade de conservacao de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"gerencia_regional": gerencia}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_reserva_biosfera(db: AsyncIOMotorDatabase, id: str, reserva: str):
    logger.info(
        "Atualizando reserva da biosfera da unidade de conservacao de id=%s", id
    )
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"reserva_biosfera": reserva}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)
