from datetime import datetime
from typing import Any

from bson import ObjectId
from pydantic import BaseModel, ConfigDict, Field

from app.models.models import (
    AtoCriacao,
    CategoriaManejo,
    Localizacao,
    ValoresFinanceiros,
)


class BaseCreateSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    def to_mongo(self) -> dict[str, Any]:
        dados = self.model_dump(exclude_none=True, mode="python")
        if "uc_id" in dados and isinstance(dados["uc_id"], str):
            dados["uc_id"] = ObjectId(dados["uc_id"])
        if "ucs_ids" in dados and isinstance(dados["ucs_ids"], list):
            dados["ucs_ids"] = [
                ObjectId(uid) if isinstance(uid, str) else uid for uid in dados["ucs_ids"]
            ]
        return dados


class UnidadeConservacaoCreate(BaseCreateSchema):
    codigo_cnuc: str
    nome: str
    esfera_administrativa: str
    categoria_manejo: CategoriaManejo
    ato_criacao: AtoCriacao
    area_estimada_ha: float | None = None
    localizacao: Localizacao
    bioma_declarado: str
    orgao_gestor: str
    nucleo_gestao_integrada: str | None = None
    gerencia_regional: str | None = None
    reserva_biosfera: str | None = None


class PlanoManejoCreate(BaseCreateSchema):
    uc_id: str
    possui_plano: bool
    numero_processo_aprovacao: str | None = None
    data_portaria_aprovacao: datetime | None = None
    portaria_aprovacao: str | None = None
    numero_processo_revisao: str | None = None
    data_portaria_ultima_revisao: datetime | None = None


class QueimadaCreate(BaseCreateSchema):
    uc_id: str
    aceiro_ha: float
    queima_prescrita_ha: float
    queima_controlada_ha: float
    total_manejo_ha: float
    total_incendio_ha: float
    presenca_indigenas_isolados: int


class MonitoramentoCreate(BaseCreateSchema):
    uc_id: str
    coordenacao_regional_icmbio: str
    programa_monitora: str | None = None
    projetos_especiais: list[str] | None = Field(default_factory=list)
    subprograma_terrestre: str | None = None
    componente_florestal_alvo_global: str | None = None
    componente_campestre_savanico: str | None = None


class CompensacaoAmbientalCreate(BaseCreateSchema):
    uc_id: str
    acao: str
    modalidade: str
    tipologia: str
    orgao_licenciador: str
    empreendedor: str
    empreendimento: str
    valores_financeiros: ValoresFinanceiros


class FaunaCreate(BaseCreateSchema):
    ucs_ids: list[str] | None = Field(default_factory=list)
    taxon: str
    grupo_avaliado: str
    categoria_validacao: str
    data_validacao: datetime
    presente_lista_oficial: bool
    biomas_ocorrencia: list[str] | None = Field(default_factory=list)