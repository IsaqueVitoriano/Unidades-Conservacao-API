import io
import textwrap
import matplotlib
from typing import Any

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def salvar_buffer(fig) -> bytes:
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    buffer.seek(0)
    return buffer.getvalue()


def formatar_rotulo(texto: str, largura: int = 42) -> str:
    return textwrap.fill((texto or "Não informado").strip(), width=largura)


def configurar_eixos(
    ax, titulo: str, xlabel: str = "", ylabel: str = "", grade: str = "x"
):
    ax.set_title(titulo, fontsize=11, fontweight="bold", pad=12)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=9)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=9)
    ax.tick_params(axis="both", labelsize=8.5)
    ax.grid(axis=grade, linestyle="--", alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(x=0.16 if grade == "x" else 0.05, y=0.16 if grade == "y" else 0.05)


def preencher_nulos(dados: Any, texto_padrao: str = "Não informado") -> Any:
    if isinstance(dados, list):
        return [preencher_nulos(item, texto_padrao) for item in dados]
    if isinstance(dados, dict):
        return {
            chave: (
                texto_padrao
                if valor is None or (isinstance(valor, str) and not valor.strip())
                else preencher_nulos(valor, texto_padrao)
            )
            for chave, valor in dados.items()
        }
    return dados
