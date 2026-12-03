from datetime import datetime
from typing import ClassVar, Optional, Any

from pydantic import BaseModel, ConfigDict, Field
from pyobjectID import PyObjectId


class MongoBaseModel(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
    )

    def to_mongo(self) -> dict[str, Any]:
        return self.model_dump(
            by_alias=True,
            exclude_none=True,
            mode="python",
        )

class CategoriaManejo(BaseModel):
    sigla: str
    nomenclatura_nacional: str
    grupo: str


class AtoCriacao(BaseModel):
    ano: int
    instrumento: str


class Localizacao(BaseModel):
    ufs: list[str]
    municipios: list[str]


class ValoresFinanceiros(BaseModel):
    destinado: float
    em_execucao: float
    disponivel: float
    executado: float


###### Coleções

class UnidadeConservacao(MongoBaseModel):
    collection_name: ClassVar[str] = "unidades_conservacao"

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    codigo_cnuc: str
    nome: str
    esfera_administrativa: str
    categoria_manejo: CategoriaManejo
    ato_criacao: AtoCriacao
    area_estimada_ha: float
    localizacao: Localizacao
    bioma_declarado: str
    orgao_gestor: str
    nucleo_gestao_integrada: str
    gerencia_regional: str
    reserva_biosfera: str


class PlanoManejo(MongoBaseModel):
    collection_name: ClassVar[str] = "planos_manejo"

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    uc_id: PyObjectId
    possui_plano: bool
    numero_processo_aprovacao: Optional[str] = None
    data_portaria_aprovacao: Optional[datetime] = None
    portaria_aprovacao: Optional[str] = None
    numero_processo_revisao: Optional[str] = None
    data_portaria_ultima_revisao: Optional[datetime] = None


class Queimada(MongoBaseModel):
    collection_name: ClassVar[str] = "queimadas"

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    uc_id: PyObjectId
    aceiro_ha: float
    queima_prescrita_ha: float
    queima_controlada_ha: float
    total_manejo_ha: float
    total_incendio_ha: float
    presenca_indigenas_isolados: int


class Monitoramento(MongoBaseModel):
    collection_name: ClassVar[str] = "monitoramentos"

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    uc_id: PyObjectId
    coordenacao_regional_icmbio: str
    programa_monitora: str
    projetos_especiais: list[str]
    subprograma_terrestre: str
    componente_florestal_alvo_global: str
    componente_campestre_savanico: str


class CompensacaoAmbiental(MongoBaseModel):
    collection_name: ClassVar[str] = "compensacoes_ambientais"

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    uc_id: PyObjectId
    acao: str
    modalidade: str
    tipologia: str
    orgao_licenciador: str
    empreendedor: str
    empreendimento: str
    valores_financeiros: ValoresFinanceiros


class Fauna(MongoBaseModel):
    collection_name: ClassVar[str] = "faunas"

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    ucs_ids: list[PyObjectId]
    taxon: str
    grupo_avaliado: str
    categoria_validacao: str
    data_validacao: datetime
    presente_lista_oficial: bool
    biomas_ocorrencia: list[str]



MAPPING_COLLECTIONS: dict[str, type[MongoBaseModel]] = {
    UnidadeConservacao.collection_name: UnidadeConservacao,
    PlanoManejo.collection_name: PlanoManejo,
    Queimada.collection_name: Queimada,
    Monitoramento.collection_name: Monitoramento,
    CompensacaoAmbiental.collection_name: CompensacaoAmbiental,
    Fauna.collection_name: Fauna
}
