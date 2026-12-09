from datetime import datetime
from typing import Any, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument
from pyobjectID import PyObjectId

from app.models.models import PlanoManejo

COLLECTION = PlanoManejo.collection_name


async def criar(db: AsyncIOMotorDatabase, plano: PlanoManejo):
    plano_dict = plano.to_mongo()
    plano_dict.pop("_id", None)
    resultado = await db[COLLECTION].insert_one(plano_dict)
    return await db[COLLECTION].find_one({"_id": resultado.inserted_id})


async def listar(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50):
    return await db[COLLECTION].find().skip(skip).limit(limit).to_list(length=limit)


async def buscar_por_id(db: AsyncIOMotorDatabase, id: PyObjectId):
    return await db[COLLECTION].find_one({"_id": ObjectId(id)})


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

    return await db[COLLECTION].find(filtro).to_list(length=100)


async def buscar_por_periodo_aprovacao(
    db: AsyncIOMotorDatabase, inicio: datetime, fim: datetime
):
    filtro = {"data_portaria_aprovacao": {"$gte": inicio, "$lte": fim}}
    return await db[COLLECTION].find(filtro).to_list(length=100)


async def buscar_por_periodo_revisao(
    db: AsyncIOMotorDatabase, inicio: datetime, fim: datetime
):
    filtro = {"data_portaria_ultima_revisao": {"$gte": inicio, "$lte": fim}}
    return await db[COLLECTION].find(filtro).to_list(length=100)


async def atualizar_uc_id(db: AsyncIOMotorDatabase, id: PyObjectId, uc_id: PyObjectId):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"uc_id": ObjectId(uc_id)}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_possui_plano(db: AsyncIOMotorDatabase, id: PyObjectId, possui_plano: bool):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"possui_plano": possui_plano}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_processo_aprovacao(
    db: AsyncIOMotorDatabase, id: PyObjectId, numero: Optional[str]
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"numero_processo_aprovacao": numero}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_data_aprovacao(
    db: AsyncIOMotorDatabase, id: PyObjectId, data: Optional[datetime]
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"data_portaria_aprovacao": data}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_portaria_aprovacao(
    db: AsyncIOMotorDatabase, id: PyObjectId, portaria: Optional[str]
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"portaria_aprovacao": portaria}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_processo_revisao(
    db: AsyncIOMotorDatabase, id: PyObjectId, numero: Optional[str]
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"numero_processo_revisao": numero}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_data_revisao(
    db: AsyncIOMotorDatabase, id: PyObjectId, data: Optional[datetime]
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"data_portaria_ultima_revisao": data}},
        return_document=ReturnDocument.AFTER,
    )