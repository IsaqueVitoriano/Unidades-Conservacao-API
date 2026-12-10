import matplotlib.pyplot as plt
from app.utils.visualizacoesUtils import (
    configurar_eixos,
    formatar_rotulo,
    salvar_buffer,
)


def grafico_ranking_maiores_ucs(dados: list[dict]) -> bytes:
    fig, ax = plt.subplots(
        figsize=(10, max(5.0, len(dados) * 0.65)), constrained_layout=True
    )

    nomes = [formatar_rotulo(d.get("nome", "Não informado")) for d in dados][::-1]
    areas = [(d.get("area_estimada_ha") or 0) / 1_000_000 for d in dados][::-1]

    barras = ax.barh(nomes, areas, color="seagreen")
    ax.bar_label(barras, fmt=" %.2f mi ha", padding=4, fontsize=8.5)
    configurar_eixos(
        ax,
        "Maiores Unidades de Conservação (milhões de ha)",
        xlabel="Área (milhões de ha)",
    )

    return salvar_buffer(fig)


def grafico_alerta_critico_incendios(dados: list[dict]) -> bytes:
    fig, ax = plt.subplots(
        figsize=(10, max(5.0, len(dados) * 0.65)), constrained_layout=True
    )

    nomes = [formatar_rotulo(d.get("nome_uc", "Não informado")) for d in dados][::-1]
    incendio = [d.get("total_incendio_ha") or 0 for d in dados][::-1]
    manejo = [d.get("total_manejo_ha") or 0 for d in dados][::-1]

    y = range(len(nomes))
    b1 = ax.barh(
        [i + 0.18 for i in y],
        incendio,
        height=0.36,
        label="Incêndio (ha)",
        color="crimson",
    )
    b2 = ax.barh(
        [i - 0.18 for i in y],
        manejo,
        height=0.36,
        label="Manejo (ha)",
        color="steelblue",
    )

    ax.bar_label(b1, fmt=" {:,.0f}", padding=4, fontsize=8)
    ax.bar_label(b2, fmt=" {:,.0f}", padding=4, fontsize=8)
    ax.set_yticks(list(y), labels=nomes)
    ax.legend()
    configurar_eixos(ax, "Incêndio vs. Manejo Preventivo", xlabel="Hectares (ha)")

    return salvar_buffer(fig)


def grafico_queimadas_por_bioma(dados: list[dict]) -> bytes:
    fig, ax = plt.subplots(figsize=(10, 5), constrained_layout=True)

    biomas = [
        formatar_rotulo(d.get("bioma") or "Não informado", largura=18) for d in dados
    ]
    incendio = [d.get("total_incendio_ha") or 0 for d in dados]
    manejo = [d.get("total_manejo_preventivo_ha") or 0 for d in dados]

    x = range(len(biomas))
    b1 = ax.bar(
        [i - 0.18 for i in x],
        incendio,
        width=0.36,
        label="Incêndio Total",
        color="orangered",
    )
    b2 = ax.bar(
        [i + 0.18 for i in x],
        manejo,
        width=0.36,
        label="Manejo Preventivo",
        color="seagreen",
    )

    ax.bar_label(b1, fmt=" {:,.0f}", padding=3, fontsize=8)
    ax.bar_label(b2, fmt=" {:,.0f}", padding=3, fontsize=8)
    ax.set_xticks(list(x), labels=biomas, rotation=15, ha="right")
    ax.legend()
    configurar_eixos(
        ax,
        "Queimadas vs. Manejo Preventivo por Bioma",
        ylabel="Hectares (ha)",
        grade="y",
    )

    return salvar_buffer(fig)


def grafico_biodiversidade_ameacada(dados: list[dict]) -> bytes:
    fig, ax = plt.subplots(
        figsize=(10, max(5.0, len(dados) * 0.65)), constrained_layout=True
    )

    nomes = [formatar_rotulo(d.get("nome_uc", "Não informado")) for d in dados][::-1]
    totais = [d.get("total_especies_ameacadas") or 0 for d in dados][::-1]

    barras = ax.barh(nomes, totais, color="rebeccapurple")
    ax.bar_label(barras, fmt=" %d spp.", padding=4, fontsize=8.5)
    configurar_eixos(
        ax, "Top UCs com Espécies Ameaçadas", xlabel="Espécies na Lista Oficial"
    )

    return salvar_buffer(fig)
