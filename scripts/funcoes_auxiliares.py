from datetime import datetime
from decimal import Decimal, InvalidOperation
import unicodedata, re, zipfile, io, csv

AUSENTES = {
    "",
    "NULO",
    "NÃO INFORMADO",
    "SEM INFORMAÇÃO.",
    "SEM INFORMAÇÃO",
    "N/A",
    "NA",
    "(NI)",
    "SEM PORTARIA",
    "SEM PROCESSO",
    "?",
    "-",
}

SIGLAS_UC = {
    "APA": "AREA DE PROTECAO AMBIENTAL",
    "ARIE": "AREA DE RELEVANTE INTERESSE ECOLOGICO",
    "ESEC": "ESTACAO ECOLOGICA",
    "FLONA": "FLORESTA NACIONAL",
    "MONA": "MONUMENTO NATURAL",
    "PARNA": "PARQUE NACIONAL",
    "RDS": "RESERVA DE DESENVOLVIMENTO SUSTENTAVEL",
    "REBIO": "RESERVA BIOLOGICA",
    "RESEX": "RESERVA EXTRATIVISTA",
    "REVIS": "REFUGIO DE VIDA SILVESTRE",
    "RVS": "REFUGIO DE VIDA SILVESTRE",
    "RPPN": "RESERVA PARTICULAR DO PATRIMONIO NATURAL",
}


def campo(linha: dict, chave: str) -> str | None:
    campo_uc = str(linha.get(chave, "") or "").strip()
    return None if campo_uc.upper() in AUSENTES else campo_uc


def numero_double(valor: str | None) -> float | None:
    if valor is None:
        return None
    try:
        limpo = (
            valor.replace("R$", "").replace(" ", "").replace(".", "").replace(",", ".")
        )
        return float(Decimal(limpo))
    except (InvalidOperation, ValueError):
        return None


def inteiro(valor: str | None) -> int | None:
    if valor is None:
        return None
    try:
        limpo = valor.replace(".", "").replace(",", ".").strip()
        return int(float(limpo))
    except (ValueError, TypeError):
        return None


def booleano(valor: str | None) -> bool | None:
    if valor is None:
        return None
    texto_maiusculo = valor.upper()
    if texto_maiusculo in {"SIM", "1", "POSSUI"}:
        return True
    if texto_maiusculo in {"NÃO", "NAO", "0", "NÃO POSSUI"}:
        return False
    return None


def data_mongo(valor: str | None) -> datetime | None:
    if not valor:
        return None
    for fmt in ("%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(valor.strip(), fmt)
        except ValueError:
            continue
    return None


def lista_texto(valor: str | None, padrao_regex: str = r"[,;/\n]+") -> list[str]:
    if not valor:
        return []
    return [item.strip() for item in re.split(padrao_regex, valor) if item.strip()]


def normalizar_coluna(nome: str) -> str:
    coluna_sem_acento = "".join(
        coluna
        for coluna in unicodedata.normalize("NFD", nome)
        if unicodedata.category(coluna) != "Mn"
    )
    return re.sub(r"[^a-zA-Z0-9]+", "_", coluna_sem_acento).strip("_").upper()


def normalizar_texto(texto: str | None) -> str | None:
    if not texto:
        return None
    sem_acento = "".join(
        caractere
        for caractere in unicodedata.normalize("NFD", texto)
        if unicodedata.category(caractere) != "Mn"
    )
    limpo = re.sub(r"\s+", " ", sem_acento).strip().upper()
    limpo = limpo.replace("PARNA E HISTORICO DO ", "PARQUE NACIONAL DO ")

    partes = limpo.split(" ", 1)
    if partes[0] in SIGLAS_UC and len(partes) > 1:
        limpo = f"{SIGLAS_UC[partes[0]]} {partes[1]}"

    return limpo


def ler_csv_do_zip(
    caminho_zip: str,
    prefixo: str = "",
    encoding: str = "utf-8-sig",
    pular_linhas: int = 0,
) -> list[dict]:
    linhas = []
    with zipfile.ZipFile(caminho_zip, "r") as arquivo_zipado:
        arquivos = [
            nome
            for nome in arquivo_zipado.namelist()
            if nome.lower().endswith(".csv") and prefixo.lower() in nome.lower()
        ]
        for nome_arq in arquivos:
            with arquivo_zipado.open(nome_arq) as arquivo_csv:
                texto = io.TextIOWrapper(arquivo_csv, encoding=encoding)
                for _ in range(pular_linhas):
                    next(texto, None)
                leitor = csv.DictReader(texto, delimiter=",")
                if leitor.fieldnames:
                    leitor.fieldnames = [
                        normalizar_coluna(col) for col in leitor.fieldnames
                    ]
                linhas.extend(leitor)
    return linhas
