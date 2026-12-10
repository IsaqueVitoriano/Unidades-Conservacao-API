from datetime import datetime
from typing import Any, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument
from pyobjectID import PyObjectId
from bson import ObjectId
from app.utils.visualizacoesUtils import preencher_nulos

from app.models.models import Fauna

import logging

logger = logging.getLogger(__name__)


COLLECTION = Fauna.collection_name


async def criar(db: AsyncIOMotorDatabase, fauna: Fauna):
    fauna_dict = fauna.to_mongo()
    fauna_dict.pop("_id", None)
    resultado = await db[COLLECTION].insert_one(fauna_dict)

    logger.info("Registrando nova fauna com id=%s", resultado.inserted_id)
    doc = await db[COLLECTION].find_one({"_id": resultado.inserted_id})
    return preencher_nulos(doc)


async def listar(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50):
    logger.info("Listando %d faunas", limit)
    docs = await db[COLLECTION].find().skip(skip).limit(limit).to_list(length=limit)
    return preencher_nulos(docs)


async def buscar_por_id(db: AsyncIOMotorDatabase, id: PyObjectId):
    logger.info("Buscando fauna com id = %s", id)
    doc = await db[COLLECTION].find_one({"_id": ObjectId(id)})
    return preencher_nulos(doc)


async def filtrar(
    db: AsyncIOMotorDatabase,
    grupo: Optional[str] = None,
    categoria: Optional[str] = None,
    bioma: Optional[str] = None,
    lista_oficial: Optional[bool] = None,
):
    filtro: dict[str, Any] = {}
    if grupo:
        filtro["grupo_avaliado"] = {"$regex": grupo, "$options": "i"}
    if categoria:
        filtro["categoria_validacao"] = {"$regex": categoria, "$options": "i"}
    if bioma:
        filtro["biomas_ocorrencia"] = {"$in": [bioma]}
    if lista_oficial is not None:
        filtro["presente_lista_oficial"] = lista_oficial

    logger.info(
        "Filtrando faunas com base nos criterios: %s, %s, %s, %s",
        (grupo or "").strip(),
        (categoria or "").strip(),
        (bioma or "").strip(),
        lista_oficial if lista_oficial is not None else "",
    )
    docs = await db[COLLECTION].find(filtro).to_list(length=100)
    return preencher_nulos(docs)


async def buscar_por_periodo_validacao(
    db: AsyncIOMotorDatabase, inicio: datetime, fim: datetime
):
    filtro = {"data_validacao": {"$gte": inicio, "$lte": fim}}

    logger.info(
        "Buscando fauna por periodo de validacao, inicio=%s e fim=%s",
        inicio,
        fim,
    )
    docs = await db[COLLECTION].find(filtro).to_list(length=100)
    return preencher_nulos(docs)


async def atualizar_ucs_ids(db: AsyncIOMotorDatabase, id: PyObjectId, ucs_ids: list[PyObjectId]):
    oids = [ObjectId(uid) for uid in ucs_ids]

    logger.info("Atualizando unidade de conservacao, das faunas, de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"ucs_ids": oids}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)

async def atualizar_taxon(db: AsyncIOMotorDatabase, id: PyObjectId, taxon: str):
    logger.info("Atualizando taxon da fauna de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"taxon": taxon}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_grupo(db: AsyncIOMotorDatabase, id: PyObjectId, grupo: str):
    logger.info("Atualizando grupo da fauna de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"grupo_avaliado": grupo}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_categoria(db: AsyncIOMotorDatabase, id: PyObjectId, categoria: str):
    logger.info("Atualizando categoria da fauna de id=%s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"categoria_validacao": categoria}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_data_validacao(db: AsyncIOMotorDatabase, id: PyObjectId, data: datetime):
    logger.info("Atualizando fauna por periodo de validacao, de id= %s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"data_validacao": data}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_lista_oficial(db: AsyncIOMotorDatabase, id: PyObjectId, presente: bool):
    logger.info("Atualizando a lista oficial da fauna de id= %s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"presente_lista_oficial": presente}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)


async def atualizar_biomas(db: AsyncIOMotorDatabase, id: PyObjectId, biomas: list[str]):
    logger.info("Atualizando fauna por bioma, de id= %s", id)
    doc = await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"biomas_ocorrencia": biomas}},
        return_document=ReturnDocument.AFTER,
    )
    return preencher_nulos(doc)