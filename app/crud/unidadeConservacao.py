from typing import Any, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument
from pyobjectID import PyObjectId

from app.models.models import (
    AtoCriacao,
    CategoriaManejo,
    Localizacao,
    UnidadeConservacao,
)

COLLECTION = UnidadeConservacao.collection_name


async def criar(db: AsyncIOMotorDatabase, uc: UnidadeConservacao):
    uc_dict = uc.to_mongo()
    uc_dict.pop("_id", None)
    resultado = await db[COLLECTION].insert_one(uc_dict)
    return await db[COLLECTION].find_one({"_id": resultado.inserted_id})


async def listar(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50):
    return await db[COLLECTION].find().skip(skip).limit(limit).to_list(length=limit)


async def buscar_por_id(db: AsyncIOMotorDatabase, id: PyObjectId):
    return await db[COLLECTION].find_one({"_id": ObjectId(id)})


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

    return await db[COLLECTION].find(filtro).to_list(length=100)


async def atualizar_codigo_cnuc(db: AsyncIOMotorDatabase, id: PyObjectId, codigo_cnuc: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"codigo_cnuc": codigo_cnuc}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_nome(db: AsyncIOMotorDatabase, id: PyObjectId, nome: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"nome": nome}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_esfera(db: AsyncIOMotorDatabase, id: PyObjectId, esfera: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"esfera_administrativa": esfera}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_categoria_manejo(
    db: AsyncIOMotorDatabase, id: PyObjectId, categoria: CategoriaManejo
):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"categoria_manejo": categoria.model_dump()}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_ato_criacao(db: AsyncIOMotorDatabase, id: PyObjectId, ato: AtoCriacao):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"ato_criacao": ato.model_dump()}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_area(db: AsyncIOMotorDatabase, id: PyObjectId, area_ha: float):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"area_estimada_ha": area_ha}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_localizacao(db: AsyncIOMotorDatabase, id: PyObjectId, localizacao: Localizacao):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"localizacao": localizacao.model_dump()}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_bioma(db: AsyncIOMotorDatabase, id: PyObjectId, bioma: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"bioma_declarado": bioma}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_orgao_gestor(db: AsyncIOMotorDatabase, id: PyObjectId, orgao: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"orgao_gestor": orgao}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_nucleo_gestao(db: AsyncIOMotorDatabase, id: PyObjectId, nucleo: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"nucleo_gestao_integrada": nucleo}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_gerencia_regional(db: AsyncIOMotorDatabase, id: PyObjectId, gerencia: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"gerencia_regional": gerencia}},
        return_document=ReturnDocument.AFTER,
    )


async def atualizar_reserva_biosfera(db: AsyncIOMotorDatabase, id: PyObjectId, reserva: str):
    return await db[COLLECTION].find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": {"reserva_biosfera": reserva}},
        return_document=ReturnDocument.AFTER,
    )