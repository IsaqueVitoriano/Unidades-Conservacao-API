import logging
import os
from pathlib import Path
from bson import ObjectId
from dotenv import load_dotenv
from pymongo import MongoClient

from config.logging_config import setup_logging
from scripts.funcoes_auxiliares import (
    ler_csv_do_zip,
    campo,
    numero_double,
    inteiro,
    booleano,
    data_mongo,
    normalizar_texto,
    lista_texto,
)

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
PASTA_DADOS = BASE_DIR / "dados"

load_dotenv(BASE_DIR / ".env")

ARQUIVOS = {
    "cnuc": PASTA_DADOS / "cnuc.zip",
    "manejo": PASTA_DADOS / "planos_manejo.zip",
    "queimadas": PASTA_DADOS / "queimadas.zip",
    "monitoramento": PASTA_DADOS / "monitoramentos.zip",
    "compensacao": PASTA_DADOS / "compensacoes_ambientais.zip",
    "fauna": PASTA_DADOS / "fauna.zip",
}


def transformar_uc(
    registro: dict,
    mapa_areas: dict[str, float],
    mapa_manejo_extra: dict[str, dict],
    mapa_ngi_cnuc: dict[str, str],
    mapa_ngi_nome: dict[str, str],
) -> dict:
    def ler_campo(coluna: str) -> str | None:
        return campo(registro, coluna)

    cnuc = ler_campo("CODIGO_UC")
    nome = ler_campo("NOME_DA_UC")
    nome_norm = normalizar_texto(nome)
    extra = mapa_manejo_extra.get(cnuc, {}) if cnuc else {}
    ngi = (mapa_ngi_cnuc.get(cnuc) if cnuc else None) or (
        mapa_ngi_nome.get(nome_norm) if nome_norm else None
    )

    return {
        "_id": ObjectId(),
        "codigo_cnuc": cnuc,
        "nome": nome,
        "esfera_administrativa": ler_campo("ESFERA_ADMINISTRATIVA"),
        "categoria_manejo": {
            "sigla": extra.get("sigla"),
            "nomenclatura_nacional": ler_campo("CATEGORIA_DE_MANEJO"),
            "grupo": ler_campo("GRUPO"),
        },
        "ato_criacao": {
            "ano": inteiro(ler_campo("ANO_DE_CRIACAO")),
            "instrumento": ler_campo("ATO_LEGAL_DE_CRIACAO"),
        },
        "area_estimada_ha": mapa_areas.get(cnuc) if cnuc else None,
        "localizacao": {
            "ufs": lista_texto(ler_campo("UF"), padrao_regex=r"[,;/]+"),
            "municipios": lista_texto(
                ler_campo("MUNICIPIOS_ABRANGIDOS"), padrao_regex=r"[,;]+"
            ),
        },
        "bioma_declarado": ler_campo("BIOMA_DECLARADO"),
        "orgao_gestor": ler_campo("ORGAO_GESTOR"),
        "nucleo_gestao_integrada": ngi,
        "gerencia_regional": extra.get("gr"),
        "reserva_biosfera": ler_campo("RESERVA_DA_BIOSFERA"),
    }


def transformar_plano_manejo(
    registro: dict, indice_ucs: dict[str, ObjectId]
) -> dict | None:
    def ler_campo(coluna: str) -> str | None:
        return campo(registro, coluna)

    cnuc = ler_campo("CNUC")
    if not cnuc:
        return None

    uc_id = indice_ucs.get(cnuc)
    if not uc_id:
        return None

    return {
        "_id": ObjectId(),
        "uc_id": uc_id,
        "possui_plano": booleano(ler_campo("A_UC_POSSUI_PLANO_DE_MANEJO_SIM_NAO")),
        "numero_processo_aprovacao": ler_campo(
            "N_DO_PROCESSO_DO_PLANO_DE_MANEJO_00000_000000_0000_00_NA"
        ),
        "data_portaria_aprovacao": data_mongo(
            ler_campo(
                "DATA_DE_PUBLICACAO_DA_PORTARIA_DE_APROVACAO_DO_PLANO_DE_MANEJO_DD_MM_AAAA_NA"
            )
        ),
        "portaria_aprovacao": ler_campo(
            "N_DA_PORTARIA_DE_APROVACAO_DO_PLANO_DE_MANEJO_000_NA"
        ),
        "numero_processo_revisao": ler_campo(
            "N_DO_PROCESSO_DE_REVISAO_DO_PLANO_DE_MANEJO_00000_000000_NA"
        ),
        "data_portaria_ultima_revisao": data_mongo(
            ler_campo(
                "DATA_DE_PUBLICACAO_DA_ULTIMA_PORTARIA_DE_REVISAO_DO_PM_PG_DD_MM_AAAA_NA"
            )
        ),
    }


def transformar_queimada(
    registro: dict, indice_nomes: dict[str, ObjectId]
) -> dict | None:
    def ler_campo(coluna: str) -> str | None:
        return campo(registro, coluna)

    nome_bruto = ler_campo("UNIDADE_DE_CONSERVACAO")
    if not nome_bruto or nome_bruto.upper() == "TOTAL":
        return None

    nome_norm = normalizar_texto(nome_bruto)
    uc_id = indice_nomes.get(nome_norm) if nome_norm else None
    if not uc_id:
        return None

    return {
        "_id": ObjectId(),
        "uc_id": uc_id,
        "aceiro_ha": numero_double(ler_campo("ACEIRO_HA")),
        "queima_prescrita_ha": numero_double(ler_campo("QUEIMA_PRESCRITA_HA")),
        "queima_controlada_ha": numero_double(ler_campo("QUEIMA_CONTROLADA_HA")),
        "total_manejo_ha": numero_double(ler_campo("TOTAL_MANEJO_HA")),
        "total_incendio_ha": numero_double(ler_campo("TOTAL_INCENDIO_HA")),
        "presenca_indigenas_isolados": inteiro(ler_campo("INDIGENAS_ISOLADOS_HA")),
    }


def transformar_monitoramento(
    registro: dict, indice_ucs: dict[str, ObjectId]
) -> dict | None:
    def ler_campo(coluna: str) -> str | None:
        return campo(registro, coluna)

    cnuc = ler_campo("CODIGO_CNUC")
    if not cnuc:
        return None

    uc_id = indice_ucs.get(cnuc)
    if not uc_id:
        return None

    return {
        "_id": ObjectId(),
        "uc_id": uc_id,
        "coordenacao_regional_icmbio": ler_campo("COORDENACAO_REGIONAL_ICMBIO"),
        "programa_monitora": ler_campo("PROGRAMA_MONITORA"),
        "projetos_especiais": lista_texto(
            ler_campo("PROJETOS_ESPECIAIS"), padrao_regex=r"[,;]+"
        ),
        "subprograma_terrestre": ler_campo("SUBPROGRAMA_TERRESTRE"),
        "componente_florestal_alvo_global": ler_campo(
            "COMPONENTE_FLORESTAL_ALVO_GLOBAL"
        ),
        "componente_campestre_savanico": ler_campo("COMPONENTE_CAMPESTRE_SAVANICO"),
    }


def transformar_compensacao(
    registro: dict, indice_ucs: dict[str, ObjectId]
) -> dict | None:
    def ler_campo(coluna: str) -> str | None:
        return campo(registro, coluna)

    cnuc = ler_campo("CNUC")
    if not cnuc:
        return None

    uc_id = indice_ucs.get(cnuc)
    if not uc_id:
        return None

    return {
        "_id": ObjectId(),
        "uc_id": uc_id,
        "acao": ler_campo("ACAO"),
        "modalidade": ler_campo("MODALIDADE"),
        "tipologia": ler_campo("TIPOLOGIA"),
        "orgao_licenciador": ler_campo("ORGAO_LICENCIADOR"),
        "empreendedor": ler_campo("EMPREENDEDOR"),
        "empreendimento": ler_campo("EMPREENDIMENTO"),
        "valores_financeiros": {
            "destinado": numero_double(ler_campo("VALOR_DESTINADO_NAO_DISPONIVEL_R")),
            "em_execucao": numero_double(ler_campo("VALOR_EM_EXECUCAO_R")),
            "disponivel": numero_double(ler_campo("VALOR_DISPONIVEL_R")),
            "executado": numero_double(ler_campo("VALOR_EXECUTADO_R")),
        },
    }


def transformar_fauna(registro: dict, indice_nomes: dict[str, ObjectId]) -> dict:
    def ler_campo(coluna: str) -> str | None:
        return campo(registro, coluna)

    nomes_ucs = lista_texto(ler_campo("UNIDADE_DE_CONSERVACAO"), padrao_regex=r"[\n;]+")
    ucs_ids = []
    for nome in nomes_ucs:
        nome_norm = normalizar_texto(nome)
        if nome_norm and nome_norm in indice_nomes:
            ucs_ids.append(indice_nomes[nome_norm])

    return {
        "_id": ObjectId(),
        "ucs_ids": ucs_ids,
        "taxon": ler_campo("TAXON"),
        "grupo_avaliado": ler_campo("GRUPO_AVALIADO"),
        "categoria_validacao": ler_campo("CATEGORIA_VALIDACAO"),
        "data_validacao": data_mongo(ler_campo("DATA_VALIDACAO")),
        "presente_lista_oficial": booleano(
            ler_campo("PRESENTE_EM_LISTA_OFICIAL_PORTARIA_MMA_148_22")
        ),
        "biomas_ocorrencia": lista_texto(ler_campo("BIOMAS"), padrao_regex=r"[,;]+"),
    }


def executar_etl(
    mongo_uri: str,
    nome_banco: str = "unidade_conservacao_db",
):
    logger.info("Iniciando processo de ETL para o banco '%s'", nome_banco)

    linhas_manejo = ler_csv_do_zip(str(ARQUIVOS["manejo"]))
    linhas_compensacao = ler_csv_do_zip(str(ARQUIVOS["compensacao"]))
    linhas_queimadas = ler_csv_do_zip(str(ARQUIVOS["queimadas"]))

    mapa_areas = {}
    mapa_manejo_extra = {}
    for registro in linhas_manejo:
        cod = campo(registro, "CNUC")
        if cod:
            mapa_areas[cod] = numero_double(campo(registro, "AREA_ESTIMADA_DA_UC_HA"))
            mapa_manejo_extra[cod] = {
                "sigla": campo(registro, "SIGLA_DA_CATEGORIA_DA_UC"),
                "gr": campo(registro, "GERENCIA_REGIONAL"),
            }

    mapa_ngi_cnuc = {}
    for registro in linhas_compensacao:
        cod = campo(registro, "CNUC")
        ngi = campo(registro, "NGI")
        if cod and ngi:
            mapa_ngi_cnuc[cod] = ngi

    mapa_ngi_nome = {}
    for registro in linhas_queimadas:
        nome_norm = normalizar_texto(campo(registro, "UNIDADE_DE_CONSERVACAO"))
        ngi = campo(registro, "NGI")
        if nome_norm and ngi:
            mapa_ngi_nome[nome_norm] = ngi

    docs_uc = []
    indice_ucs = {}
    indice_nomes = {}
    for registro in ler_csv_do_zip(str(ARQUIVOS["cnuc"])):
        doc = transformar_uc(
            registro, mapa_areas, mapa_manejo_extra, mapa_ngi_cnuc, mapa_ngi_nome
        )
        docs_uc.append(doc)
        if doc["codigo_cnuc"]:
            indice_ucs[doc["codigo_cnuc"]] = doc["_id"]
        if doc["nome"]:
            nome_norm = normalizar_texto(doc["nome"])
            if nome_norm:
                indice_nomes[nome_norm] = doc["_id"]

    colecoes = {
        "unidades_conservacao": docs_uc,
        "planos_manejo": [
            documento
            for registro in linhas_manejo
            if (documento := transformar_plano_manejo(registro, indice_ucs))
        ],
        "queimadas": [
            documento
            for registro in linhas_queimadas
            if (documento := transformar_queimada(registro, indice_nomes))
        ],
        "monitoramentos": [
            documento
            for registro in ler_csv_do_zip(
                str(ARQUIVOS["monitoramento"]), pular_linhas=1
            )
            if (documento := transformar_monitoramento(registro, indice_ucs))
        ],
        "compensacoes_ambientais": [
            documento
            for registro in linhas_compensacao
            if (documento := transformar_compensacao(registro, indice_ucs))
        ],
        "fauna": [
            transformar_fauna(registro, indice_nomes)
            for registro in ler_csv_do_zip(str(ARQUIVOS["fauna"]))
        ],
    }

    with MongoClient(mongo_uri) as client:
        db = client[nome_banco]
        for nome_colecao, documentos in colecoes.items():
            if documentos:
                db[nome_colecao].delete_many({})
                db[nome_colecao].insert_many(documentos)
                logger.info("[%s] %d registros salvos.", nome_colecao, len(documentos))
            else:
                logger.warning(
                    "[%s] Nenhum registro encontrado para insercao.", nome_colecao
                )

    logger.info("ETL concluido com sucesso.")


if __name__ == "__main__":
    setup_logging(environment=os.getenv("ENVIRONMENT", "development"))

    uri = os.getenv("MONGO_URI")
    banco = os.getenv("MONGO_DB_NAME", "unidade_conservacao_db")

    if not uri:
        logger.error("Variável MONGO_URI não encontrada no arquivo .env")
        raise ValueError("Variável MONGO_URI não encontrada no arquivo .env")

    executar_etl(mongo_uri=uri, nome_banco=banco)
