from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.models import (
    CompensacaoAmbiental,
    Fauna,
    Monitoramento,
    PlanoManejo,
    Queimada,
    UnidadeConservacao,
)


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
        {"$sort": {"area_total_ha": -1}},
    ]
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
    return await db[Fauna.collection_name].aggregate(pipeline).to_list(length=100)