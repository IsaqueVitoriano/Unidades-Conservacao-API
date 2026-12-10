import logging
from datetime import datetime
from typing import Any, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument
from pyobjectID import PyObjectId

from app.models.models import PlanoManejo
from app.utils.visualizacoesUtils import preencher_nulos

COLLECTION = PlanoManejo.collection_name

logger = logging.getLogger(__name__)


async def criar(db: AsyncIOMotorDatabase, plano: PlanoManejo):
    plano_dict = plano.to_mongo()
    plano_dict.pop("_id", None)
    resultado = await db[COLLECTION].insert_one(plano_dict)

    logger.info("Registrando novo plano de manejo com id=%s", resultado.inserted_id)
    doc = await db[COLLECTION].find_one({"_id": resultado.inserted_id})
    return preencher_nulos(doc)


async def listar(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50):
    logger.info("Listando %d planos de manejo", limit)
    docs = await db[COLLECTION].find().skip(skip).limit(limit).to_list(length=limit)
    return preencher_nulos(docs)


async def buscar_por_id(db: AsyncIOMotorDatabase, id: PyObjectId):
    logger.info("Buscando plano de manejo com id=%s", id)
    doc = await db[COLLECTION].find_one({"_id": ObjectId(id)})
    return preencher_nulos(doc)


async def filtrar(
    db: AsyncIOMotorDatabase,
    possui_plano: Optional[bool] = None,
    uc_id: Optional[PyObjectId] = None,
):
    filtro: dict[str, Any] = {}
    if possui_plano is not None:
        filtro["possui_plano"] = possui_plano
    if uc_id is not None:
        filtro["uc_id"] = ObjectId(uc_id)

    logger.info(
        "Filtrando planos de manejo com base nos criterios: %s, %s",
        possui_plano if possui_plano is not None else "",
        uc_id if uc_id is not None else "",
    )
    docs = await db[COLLECTION].find(filtro).to_list(length=100)
    return preencher_nulos(docs)


async def buscar_por_periodo_aprovacao(
    db: AsyncIOMotorDatabase, inicio: datetime, fim: datetime
):
    filtro = {"data_portaria_aprovacao": {"$gte": inicio, "$lte": fim}}

    logger.info(
        "Buscando plano de manejo por periodo de aprovacao, inicio=%s e fim=%s",
        inicio,
        fim,
    )
    docs = await db[COLLECTION].find(filtro).to_list(length=100)
    return preencher_nulos(docs)


async def buscar_por_periodo_revisao(
    db: AsyncIOMotorDatabase, inicio: datetime, fim: datetime
):
    filtro = {"data_portaria_ultima_revisao": {"$gte": inicio, "$lte": fim}}

    logger.info(
        "Buscando plano de manejo por periodo de revisao, inicio=%s e fim=%s",
        inicio,
        fim,
    )
    docs = await db[COLLECTION].find(filtro).to_list(length=100)
    return preencher_nulos(docs)


async def atualizar_uc_id(db: AsyncIOMotorDatabase, id: PyObjectId, uc_id: PyObjectId):
    logger.info("Atualizando unidade de conservacao do plano de manejo de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"uc_id": ObjectId(uc_id)}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_possui_plano(db: AsyncIOMotorDatabase, id: PyObjectId, possui_plano: bool):
    logger.info("Atualizando possui_plano do plano de manejo de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"possui_plano": possui_plano}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_processo_aprovacao(
    db: AsyncIOMotorDatabase, id: PyObjectId, numero: Optional[str]
):
    logger.info("Atualizando processo de aprovacao do plano de manejo de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"numero_processo_aprovacao": numero}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_data_aprovacao(
    db: AsyncIOMotorDatabase, id: PyObjectId, data: Optional[datetime]
):
    logger.info("Atualizando data de aprovacao do plano de manejo de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"data_portaria_aprovacao": data}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_portaria_aprovacao(
    db: AsyncIOMotorDatabase, id: PyObjectId, portaria: Optional[str]
):
    logger.info("Atualizando portaria de aprovacao do plano de manejo de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"portaria_aprovacao": portaria}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_processo_revisao(
    db: AsyncIOMotorDatabase, id: PyObjectId, numero: Optional[str]
):
    logger.info("Atualizando processo de revisao do plano de manejo de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"numero_processo_revisao": numero}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_data_revisao(
    db: AsyncIOMotorDatabase, id: PyObjectId, data: Optional[datetime]
):
    logger.info("Atualizando data de revisao do plano de manejo de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"data_portaria_ultima_revisao": data}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)