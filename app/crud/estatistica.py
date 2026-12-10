from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.models import (
    CompensacaoAmbiental,
    Fauna,
    Monitoramento,
    PlanoManejo,
    Queimada,
    UnidadeConservacao,
)

import logging

logger = logging.getLogger(__name__)


async def ucs_por_bioma(db: AsyncIOMotorDatabase):
    pipeline = [
        {
            "$group": {
                "_id": "$bioma_declarado",
                "total_unidades_conservacao": {"$sum": 1},
                "area_total_ha": {"$sum": "$area_estimada_ha"},
                "area_media_ha": {"$avg": "$area_estimada_ha"},
            }
        },
        {
            "$sort": {"area_total_ha": -1}
        },
    ]

    logger.info("Exibindo estatisticas sobre a quantidade de unidades conservacao por bioma")
    return await db[UnidadeConservacao.collection_name].aggregate(pipeline).to_list(length=100)


async def planos_manejo(db: AsyncIOMotorDatabase):
    pipeline = [
        {
            "$group": {
                "_id": "$possui_plano",
                "total": {"$sum": 1},
            }
        }
    ]

    logger.info("Exibindo estatisticas sobre a quantidade de planos por manejo")
    return await db[PlanoManejo.collection_name].aggregate(pipeline).to_list(length=10)


async def queimadas(db: AsyncIOMotorDatabase):
    pipeline = [
        {
            "$group": {
                "_id": None,
                "total_registros": {"$sum": 1},
                "soma_incendio_ha": {"$sum": "$total_incendio_ha"},
                "media_incendio_ha": {"$avg": "$total_incendio_ha"},
                "soma_manejo_ha": {"$sum": "$total_manejo_ha"},
                "media_manejo_ha": {"$avg": "$total_manejo_ha"},
            }
        }
    ]

    logger.info("Exibindo estatisticas sobre as queimadas")

    resultado = await db[Queimada.collection_name].aggregate(pipeline).to_list(length=1)
    return resultado[0] if resultado else {}


async def monitoramentos_por_programa(db: AsyncIOMotorDatabase):
    pipeline = [
        {
            "$group": {
                "_id": "$programa_monitora",
                "total": {"$sum": 1},
            }
        },
        {"$sort": {"total": -1}},
    ]

    logger.info("Exibindo estatisticas sobre o total de monitoramentos por programas")
    return await db[Monitoramento.collection_name].aggregate(pipeline).to_list(length=100)


async def compensacoes_por_modalidade(db: AsyncIOMotorDatabase):
    pipeline = [
        {
            "$group": {
                "_id": "$modalidade",
                "total_acoes": {"$sum": 1},
                "total_destinado": {"$sum": "$valores_financeiros.destinado"},
                "total_em_execucao": {"$sum": "$valores_financeiros.em_execucao"},
                "total_disponivel": {"$sum": "$valores_financeiros.disponivel"},
                "total_executado": {"$sum": "$valores_financeiros.executado"},
                "media_destinado": {"$avg": "$valores_financeiros.destinado"},
            }
        }
    ]

    logger.info("Exibindo estatisticas sobre a quantidade de compensacoes por modalidades")
    return await db[CompensacaoAmbiental.collection_name].aggregate(pipeline).to_list(length=100)


async def fauna_por_categoria(db: AsyncIOMotorDatabase):
    pipeline = [
        {
            "$group": {
                "_id": "$categoria_validacao",
                "total_taxons": {"$sum": 1},
            }
        },
        {"$sort": {"total_taxons": -1}},
    ]

    logger.info("Exibindo estatisticas sobre os taxons na fauna")
    return await db[Fauna.collection_name].aggregate(pipeline).to_list(length=100)