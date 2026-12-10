import logging
from typing import Any, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument
from pyobjectID import PyObjectId

from app.models.models import Queimada
from app.utils.visualizacoesUtils import preencher_nulos

COLLECTION = Queimada.collection_name

logger = logging.getLogger(__name__)


async def criar(db: AsyncIOMotorDatabase, queimada: Queimada):
    queimada_dict = queimada.to_mongo()
    queimada_dict.pop("_id", None)
    resultado = await db[COLLECTION].insert_one(queimada_dict)

    logger.info("Registrando nova queimada com id=%s", resultado.inserted_id)
    doc = await db[COLLECTION].find_one({"_id": resultado.inserted_id})
    return preencher_nulos(doc)


async def listar(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50):
    logger.info("Listando %d queimadas", limit)
    docs = await db[COLLECTION].find().skip(skip).limit(limit).to_list(length=limit)
    return preencher_nulos(docs)


async def buscar_por_id(db: AsyncIOMotorDatabase, id: PyObjectId):
    logger.info("Buscando queimada com id=%s", id)
    doc = await db[COLLECTION].find_one({"_id": ObjectId(id)})
    return preencher_nulos(doc)


async def filtrar(
    db: AsyncIOMotorDatabase,
    incendio_min: Optional[float] = None,
    manejo_min: Optional[float] = None,
    indigenas_isolados: Optional[bool] = None,
):
    filtro: dict[str, Any] = {}
    if incendio_min is not None:
        filtro["total_incendio_ha"] = {"$gte": incendio_min}
    if manejo_min is not None:
        filtro["total_manejo_ha"] = {"$gte": manejo_min}
    if indigenas_isolados is True:
        filtro["presenca_indigenas_isolados"] = {"$gt": 0}
    elif indigenas_isolados is False:
        filtro["presenca_indigenas_isolados"] = 0

    logger.info(
        "Filtrando queimadas com base nos criterios: %s, %s, %s",
        incendio_min if incendio_min is not None else "",
        manejo_min if manejo_min is not None else "",
        indigenas_isolados if indigenas_isolados is not None else "",
    )
    docs = await db[COLLECTION].find(filtro).to_list(length=100)
    return preencher_nulos(docs)


async def atualizar_uc_id(db: AsyncIOMotorDatabase, id: PyObjectId, uc_id: PyObjectId):
    logger.info("Atualizando unidade de conservacao da queimada de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"uc_id": ObjectId(uc_id)}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_aceiro(db: AsyncIOMotorDatabase, id: PyObjectId, aceiro_ha: float):
    logger.info("Atualizando aceiro da queimada de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"aceiro_ha": aceiro_ha}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_queima_prescrita(db: AsyncIOMotorDatabase, id: PyObjectId, area_ha: float):
    logger.info("Atualizando queima prescrita da queimada de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"queima_prescrita_ha": area_ha}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_queima_controlada(db: AsyncIOMotorDatabase, id: PyObjectId, area_ha: float):
    logger.info("Atualizando queima controlada da queimada de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"queima_controlada_ha": area_ha}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_total_manejo(db: AsyncIOMotorDatabase, id: PyObjectId, total_ha: float):
    logger.info("Atualizando total de manejo da queimada de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"total_manejo_ha": total_ha}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_total_incendio(db: AsyncIOMotorDatabase, id: PyObjectId, total_ha: float):
    logger.info("Atualizando total de incendio da queimada de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"total_incendio_ha": total_ha}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_indigenas_isolados(db: AsyncIOMotorDatabase, id: PyObjectId, qtd: int):
    logger.info("Atualizando presenca de indigenas isolados da queimada de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"presenca_indigenas_isolados": qtd}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)