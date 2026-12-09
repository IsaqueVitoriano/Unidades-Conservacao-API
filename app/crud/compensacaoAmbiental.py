from typing import Any, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument
from pyobjectID import PyObjectId

from app.models.models import CompensacaoAmbiental, ValoresFinanceiros

COLLECTION = CompensacaoAmbiental.collection_name


async def criar(db: AsyncIOMotorDatabase, compensacao: CompensacaoAmbiental):
    comp_dict = compensacao.to_mongo()
    comp_dict.pop("_id", None)
    resultado = await db[COLLECTION].insert_one(comp_dict)
    return await db[COLLECTION].find_one({"_id": resultado.inserted_id})


async def listar(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50):
    return await db[COLLECTION].find().skip(skip).limit(limit).to_list(length=limit)


async def buscar_por_id(db: AsyncIOMotorDatabase, id: PyObjectId):
    return await db[COLLECTION].find_one({"_id": ObjectId(id)})


async def filtrar(
    db: AsyncIOMotorDatabase,
    modalidade: Optional[str] = None,
    empreendedor: Optional[str] = None,
    destinado_min: Optional[float] = None,
):
    filtro: dict[str, Any] = {}
    if modalidade:
        filtro["modalidade"] = {"$regex": modalidade, "$options": "i"}
    if empreendedor:
        filtro["empreendedor"] = {"$regex": empreendedor, "$options": "i"}
    if destinado_min is not None:
        filtro["valores_financeiros.destinado"] = {"$gte": destinado_min}

    return await db[COLLECTION].find(filtro).to_list(length=100)


async def atualizar_uc_id(db: AsyncIOMotorDatabase, id: PyObjectId, uc_id: PyObjectId):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"uc_id": ObjectId(uc_id)}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_acao(db: AsyncIOMotorDatabase, id: PyObjectId, acao: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"acao": acao}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_modalidade(db: AsyncIOMotorDatabase, id: PyObjectId, modalidade: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"modalidade": modalidade}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_tipologia(db: AsyncIOMotorDatabase, id: PyObjectId, tipologia: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"tipologia": tipologia}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_orgao_licenciador(db: AsyncIOMotorDatabase, id: PyObjectId, orgao: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"orgao_licenciador": orgao}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_empreendedor(db: AsyncIOMotorDatabase, id: PyObjectId, empreendedor: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"empreendedor": empreendedor}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_empreendimento(db: AsyncIOMotorDatabase, id: PyObjectId, empreendimento: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"empreendimento": empreendimento}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_valores_financeiros(
    db: AsyncIOMotorDatabase, id: PyObjectId, valores: ValoresFinanceiros
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"valores_financeiros": valores.model_dump()}},
        return_document=ReturnDocument.AFTER,
    )