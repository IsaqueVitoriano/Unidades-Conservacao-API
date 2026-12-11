import logging
from typing import Any, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.utils.visualizacoesUtils import preencher_nulos

from app.models.models import (
    CompensacaoAmbiental,
    Fauna,
    Monitoramento,
    PlanoManejo,
    Queimada,
    UnidadeConservacao,
)

logger = logging.getLogger(__name__)


async def ucs_por_bioma(
    db: AsyncIOMotorDatabase,
    esfera: Optional[str] = None,
    area_min_ha: Optional[float] = None,
) -> list[dict[str, Any]]:
    filtro_match: dict[str, Any] = {}
    if esfera:
        filtro_match["esfera_administrativa"] = {"$regex": esfera, "$options": "i"}
    if area_min_ha is not None:
        filtro_match["area_estimada_ha"] = {"$gt": area_min_ha}

    pipeline: list[dict[str, Any]] = []
    if filtro_match:
        pipeline.append({"$match": filtro_match})

    pipeline.extend(
        [
            {
                "$group": {
                    "_id": {"$ifNull": ["$bioma_declarado", "Não informado"]},
                    "total_unidades_conservacao": {"$sum": 1},
                    "area_total_ha": {"$sum": "$area_estimada_ha"},
                    "area_media_ha": {"$avg": "$area_estimada_ha"},
                }
            },
            {"$sort": {"area_total_ha": -1}},
            {
                "$project": {
                    "_id": 0,
                    "bioma": "$_id",
                    "total_unidades_conservacao": 1,
                    "area_total_ha": {"$ifNull": ["$area_total_ha", 0.0]},
                    "area_media_ha": {"$ifNull": ["$area_media_ha", 0.0]},
                }
            },
        ]
    )

    logger.info("Consultando estatisticas de unidades de conservacao por bioma")
    resultado = (
        await db[UnidadeConservacao.collection_name]
        .aggregate(pipeline)
        .to_list(length=100)
    )
    return preencher_nulos(resultado)


async def planos_manejo(db: AsyncIOMotorDatabase) -> dict[str, Any]:
    pipeline_por_bioma = [
        {"$match": {"possui_plano": True}},
        {
            "$lookup": {
                "from": UnidadeConservacao.collection_name,
                "localField": "uc_id",
                "foreignField": "_id",
                "as": "uc",
            }
        },
        {"$unwind": "$uc"},
        {
            "$group": {
                "_id": {"$ifNull": ["$uc.bioma_declarado", "Não informado"]},
                "total_ucs_com_plano": {"$sum": 1},
            }
        },
        {"$sort": {"total_ucs_com_plano": -1}},
        {
            "$project": {
                "_id": 0,
                "bioma": "$_id",
                "total_ucs_com_plano": 1,
            }
        },
    ]

    por_bioma = (
        await db[PlanoManejo.collection_name]
        .aggregate(pipeline_por_bioma)
        .to_list(length=100)
    )
    total_geral = sum(item["total_ucs_com_plano"] for item in por_bioma)

    logger.info("Consultando estatisticas de planos de manejo")
    return preencher_nulos(
        {
            "total_ucs_com_plano_manejo": total_geral,
            "por_bioma": por_bioma,
        }
    )


async def queimadas(db: AsyncIOMotorDatabase) -> dict[str, Any]:
    pipeline = [
        {
            "$match": {
                "$or": [
                    {"total_incendio_ha": {"$gt": 0}},
                    {"total_manejo_ha": {"$gt": 0}},
                ]
            }
        },
        {
            "$group": {
                "_id": None,
                "total_registros": {"$sum": 1},
                "soma_incendio_ha": {"$sum": "$total_incendio_ha"},
                "media_incendio_ha": {"$avg": "$total_incendio_ha"},
                "soma_manejo_ha": {"$sum": "$total_manejo_ha"},
                "media_manejo_ha": {"$avg": "$total_manejo_ha"},
            }
        },
        {
            "$project": {
                "_id": 0,
                "total_registros": 1,
                "soma_incendio_ha": {"$ifNull": ["$soma_incendio_ha", 0.0]},
                "media_incendio_ha": {"$ifNull": ["$media_incendio_ha", 0.0]},
                "soma_manejo_ha": {"$ifNull": ["$soma_manejo_ha", 0.0]},
                "media_manejo_ha": {"$ifNull": ["$media_manejo_ha", 0.0]},
            }
        },
    ]

    logger.info("Consultando estatisticas gerais de queimadas")
    resultado = await db[Queimada.collection_name].aggregate(pipeline).to_list(length=1)
    return resultado[0] if resultado else {}


async def monitoramentos_por_programa(
    db: AsyncIOMotorDatabase,
) -> list[dict[str, Any]]:
    pipeline = [
        {
            "$group": {
                "_id": {"$ifNull": ["$programa_monitora", "Não informado"]},
                "total": {"$sum": 1},
            }
        },
        {"$sort": {"total": -1}},
        {
            "$project": {
                "_id": 0,
                "situacao_monitoramento": "$_id",
                "total": 1,
            }
        },
    ]

    logger.info("Consultando total de monitoramentos por programa")
    resultado = (
        await db[Monitoramento.collection_name].aggregate(pipeline).to_list(length=100)
    )
    return preencher_nulos(resultado)


async def compensacoes_por_modalidade(
    db: AsyncIOMotorDatabase,
) -> list[dict[str, Any]]:
    pipeline = [
        {
            "$group": {
                "_id": {"$ifNull": ["$modalidade", "Não informado"]},
                "total_acoes": {"$sum": 1},
                "total_destinado": {"$sum": "$valores_financeiros.destinado"},
                "total_em_execucao": {"$sum": "$valores_financeiros.em_execucao"},
                "total_disponivel": {"$sum": "$valores_financeiros.disponivel"},
                "total_executado": {"$sum": "$valores_financeiros.executado"},
                "media_destinado": {"$avg": "$valores_financeiros.destinado"},
            }
        },
        {"$sort": {"total_destinado": -1}},
        {
            "$project": {
                "_id": 0,
                "modalidade": "$_id",
                "total_acoes": 1,
                "total_destinado": {"$ifNull": ["$total_destinado", 0.0]},
                "total_em_execucao": {"$ifNull": ["$total_em_execucao", 0.0]},
                "total_disponivel": {"$ifNull": ["$total_disponivel", 0.0]},
                "total_executado": {"$ifNull": ["$total_executado", 0.0]},
                "media_destinado": {"$ifNull": ["$media_destinado", 0.0]},
            }
        },
    ]

    logger.info("Consultando estatisticas de compensacoes por modalidade")
    resultado = (
        await db[CompensacaoAmbiental.collection_name]
        .aggregate(pipeline)
        .to_list(length=100)
    )
    return preencher_nulos(resultado)


async def fauna_por_categoria(
    db: AsyncIOMotorDatabase, apenas_lista_oficial: bool = False
) -> list[dict[str, Any]]:
    filtro_match: dict[str, Any] = {}
    if apenas_lista_oficial:
        filtro_match["presente_lista_oficial"] = True

    pipeline: list[dict[str, Any]] = []
    if filtro_match:
        pipeline.append({"$match": filtro_match})

    pipeline.extend(
        [
            {
                "$group": {
                    "_id": {"$ifNull": ["$categoria_validacao", "Não informado"]},
                    "total_taxons": {"$sum": 1},
                }
            },
            {"$sort": {"total_taxons": -1}},
            {
                "$project": {
                    "_id": 0,
                    "categoria_validacao": "$_id",
                    "total_taxons": 1,
                }
            },
        ]
    )

    logger.info("Consultando estatisticas de taxons na fauna")
    resultado = await db[Fauna.collection_name].aggregate(pipeline).to_list(length=100)
    return preencher_nulos(resultado)


async def ranking_maiores_ucs(
    db: AsyncIOMotorDatabase,
    bioma: Optional[str] = None,
    uf: Optional[str] = None,
    area_min: float = 0.0,
    area_max: Optional[float] = None,
    skip: int = 0,
    limit: int = 10,
) -> list[dict[str, Any]]:
    filtro: dict[str, Any] = {"area_estimada_ha": {"$gt": area_min}}
    if area_max is not None:
        filtro["area_estimada_ha"]["$lt"] = area_max
    if bioma:
        filtro["bioma_declarado"] = {"$regex": bioma, "$options": "i"}
    if uf:
        filtro["localizacao.ufs"] = {"$in": [uf.upper()]}

    logger.info("Consultando ranking das maiores UCs com filtro=%s", filtro)
    cursor = (
        db[UnidadeConservacao.collection_name]
        .find(filtro)
        .sort("area_estimada_ha", -1)
        .skip(skip)
        .limit(limit)
    )
    resultado = await cursor.to_list(length=limit)
    return preencher_nulos(resultado)


async def alerta_critico_incendios(
    db: AsyncIOMotorDatabase,
    limite_incendio_ha: float = 1000.0,
    limit: int = 10,
) -> list[dict[str, Any]]:
    pipeline = [
        {
            "$match": {
                "total_incendio_ha": {"$gt": limite_incendio_ha},
                "$expr": {
                    "$gt": [
                        {"$ifNull": ["$total_incendio_ha", 0.0]},
                        {"$ifNull": ["$total_manejo_ha", 0.0]},
                    ]
                },
            }
        },
        {
            "$sort": {
                "total_incendio_ha": -1,
                "presenca_indigenas_isolados": -1,
            }
        },
        {"$limit": limit},
        {
            "$lookup": {
                "from": UnidadeConservacao.collection_name,
                "localField": "uc_id",
                "foreignField": "_id",
                "as": "uc",
            }
        },
        {"$unwind": "$uc"},
        {
            "$project": {
                "_id": 0,
                "nome_uc": "$uc.nome",
                "bioma": "$uc.bioma_declarado",
                "total_incendio_ha": {"$ifNull": ["$total_incendio_ha", 0.0]},
                "total_manejo_ha": {"$ifNull": ["$total_manejo_ha", 0.0]},
                "presenca_indigenas_isolados": 1,
            }
        },
    ]

    logger.info(
        "Consultando alertas criticos de incendio (> %.2f ha)", limite_incendio_ha
    )
    resultado = (
        await db[Queimada.collection_name].aggregate(pipeline).to_list(length=limit)
    )
    return preencher_nulos(resultado)


async def queimadas_por_bioma(db: AsyncIOMotorDatabase) -> list[dict[str, Any]]:
    pipeline = [
        {"$match": {"total_incendio_ha": {"$gt": 0}}},
        {
            "$lookup": {
                "from": UnidadeConservacao.collection_name,
                "localField": "uc_id",
                "foreignField": "_id",
                "as": "uc",
            }
        },
        {"$unwind": "$uc"},
        {
            "$group": {
                "_id": {"$ifNull": ["$uc.bioma_declarado", "Não informado"]},
                "ucs_atingidas": {"$sum": 1},
                "total_incendio_ha": {"$sum": "$total_incendio_ha"},
                "media_incendio_por_uc_ha": {"$avg": "$total_incendio_ha"},
                "total_manejo_preventivo_ha": {"$sum": "$total_manejo_ha"},
            }
        },
        {"$sort": {"total_incendio_ha": -1}},
        {
            "$project": {
                "_id": 0,
                "bioma": "$_id",
                "ucs_atingidas": 1,
                "total_incendio_ha": {"$ifNull": ["$total_incendio_ha", 0.0]},
                "media_incendio_por_uc_ha": {
                    "$ifNull": ["$media_incendio_por_uc_ha", 0.0]
                },
                "total_manejo_preventivo_ha": {
                    "$ifNull": ["$total_manejo_preventivo_ha", 0.0]
                },
            }
        },
    ]

    logger.info("Executando pipeline de queimadas por bioma")
    resultado = (
        await db[Queimada.collection_name].aggregate(pipeline).to_list(length=50)
    )
    return preencher_nulos(resultado)


async def ranking_biodiversidade_ameacada_por_uc(
    db: AsyncIOMotorDatabase, limit: int = 10
) -> list[dict[str, Any]]:
    pipeline = [
        {
            "$match": {
                "presente_lista_oficial": True,
                "ucs_ids": {"$exists": True, "$ne": []},
            }
        },
        {"$unwind": "$ucs_ids"},
        {
            "$group": {
                "_id": "$ucs_ids",
                "total_especies_ameacadas": {"$sum": 1},
            }
        },
        {"$sort": {"total_especies_ameacadas": -1}},
        {"$limit": limit},
        {
            "$lookup": {
                "from": UnidadeConservacao.collection_name,
                "localField": "_id",
                "foreignField": "_id",
                "as": "uc",
            }
        },
        {"$unwind": "$uc"},
        {
            "$project": {
                "_id": 0,
                "codigo_cnuc": "$uc.codigo_cnuc",
                "nome_uc": "$uc.nome",
                "bioma": "$uc.bioma_declarado",
                "esfera": "$uc.esfera_administrativa",
                "total_especies_ameacadas": 1,
            }
        },
    ]

    logger.info("Executando ranking top %d UCs com biodiversidade ameacada", limit)
    resultado = (
        await db[Fauna.collection_name].aggregate(pipeline).to_list(length=limit)
    )
    return preencher_nulos(resultado)
