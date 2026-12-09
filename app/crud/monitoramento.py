from typing import Any, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument
from pyobjectID import PyObjectId

from app.models.models import Monitoramento

COLLECTION = Monitoramento.collection_name


async def criar(db: AsyncIOMotorDatabase, monitoramento: Monitoramento):
    mon_dict = monitoramento.to_mongo()
    mon_dict.pop("_id", None)
    resultado = await db[COLLECTION].insert_one(mon_dict)
    return await db[COLLECTION].find_one({"_id": resultado.inserted_id})


async def listar(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50):
    return await db[COLLECTION].find().skip(skip).limit(limit).to_list(length=limit)


async def buscar_por_id(db: AsyncIOMotorDatabase, id: PyObjectId):
    return await db[COLLECTION].find_one({"_id": ObjectId(id)})


async def filtrar(
    db: AsyncIOMotorDatabase,
    coordenacao: Optional[str] = None,
    programa: Optional[str] = None,
    projeto: Optional[str] = None,
):
    filtro: dict[str, Any] = {}
    if coordenacao:
        filtro["coordenacao_regional_icmbio"] = {"$regex": coordenacao, "$options": "i"}
    if programa:
        filtro["programa_monitora"] = {"$regex": programa, "$options": "i"}
    if projeto:
        filtro["projetos_especiais"] = {"$in": [projeto]}

    return await db[COLLECTION].find(filtro).to_list(length=100)


async def atualizar_uc_id(db: AsyncIOMotorDatabase, id: PyObjectId, uc_id: PyObjectId):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"uc_id": ObjectId(uc_id)}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_coordenacao_regional(
    db: AsyncIOMotorDatabase, id: PyObjectId, coordenacao: str
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"coordenacao_regional_icmbio": coordenacao}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_programa_monitora(db: AsyncIOMotorDatabase, id: PyObjectId, programa: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"programa_monitora": programa}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_projetos_especiais(
    db: AsyncIOMotorDatabase, id: PyObjectId, projetos: list[str]
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"projetos_especiais": projetos}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_subprograma_terrestre(
    db: AsyncIOMotorDatabase, id: PyObjectId, subprograma: str
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"subprograma_terrestre": subprograma}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_componente_florestal(
    db: AsyncIOMotorDatabase, id: PyObjectId, componente: str
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"componente_florestal_alvo_global": componente}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_componente_campestre(
    db: AsyncIOMotorDatabase, id: PyObjectId, componente: str
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"componente_campestre_savanico": componente}},
        return_document=ReturnDocument.AFTER,
    )