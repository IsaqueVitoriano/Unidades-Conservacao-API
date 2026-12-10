from datetime import datetime
from typing import ClassVar, Any, Annotated

from pydantic import BaseModel, ConfigDict, Field, PlainSerializer, model_serializer
from pyobjectID import PyObjectId

ObjectIdStr = Annotated[
    PyObjectId,
    PlainSerializer(str, return_type=str, when_used="json"),
]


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

    @model_serializer(mode="wrap", when_used="json")
    def formatar_resposta(self, handler) -> dict[str, Any]:
        data = handler(self)
        for k, v in data.items():
            if v is None or v == "":
                data[k] = "Valor não informado"
            elif isinstance(v, dict):
                data[k] = {
                    sub_k: "Valor não informado" if (sub_v is None or sub_v == "") else sub_v
                    for sub_k, sub_v in v.items()
                }
        return data


class CategoriaManejo(BaseModel):
    sigla: str | None = None
    nomenclatura_nacional: str
    grupo: str


class AtoCriacao(BaseModel):
    ano: int
    instrumento: str


class Localizacao(BaseModel):
    ufs: list[str] | None = Field(default_factory=list)
    municipios: list[str] | None = Field(default_factory=list)


class ValoresFinanceiros(BaseModel):
    destinado: float
    em_execucao: float
    disponivel: float
    executado: float | None = None


###### Coleções

class UnidadeConservacao(MongoBaseModel):
    collection_name: ClassVar[str] = "unidades_conservacao"

    id: ObjectIdStr | None = Field(default=None, alias="_id")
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


class PlanoManejo(MongoBaseModel):
    collection_name: ClassVar[str] = "planos_manejo"

    id: ObjectIdStr | None = Field(default=None, alias="_id")
    uc_id: ObjectIdStr
    possui_plano: bool
    numero_processo_aprovacao: str | None = None
    data_portaria_aprovacao: datetime | None = None
    portaria_aprovacao: str | None = None
    numero_processo_revisao: str | None = None
    data_portaria_ultima_revisao: datetime | None = None


class Queimada(MongoBaseModel):
    collection_name: ClassVar[str] = "queimadas"

    id: ObjectIdStr | None = Field(default=None, alias="_id")
    uc_id: ObjectIdStr
    aceiro_ha: float
    queima_prescrita_ha: float
    queima_controlada_ha: float
    total_manejo_ha: float
    total_incendio_ha: float
    presenca_indigenas_isolados: int


class Monitoramento(MongoBaseModel):
    collection_name: ClassVar[str] = "monitoramentos"

    id: ObjectIdStr | None = Field(default=None, alias="_id")
    uc_id: ObjectIdStr
    coordenacao_regional_icmbio: str
    programa_monitora: str | None = None
    projetos_especiais: list[str] | None = Field(default_factory=list)
    subprograma_terrestre: str | None = None
    componente_florestal_alvo_global: str | None = None
    componente_campestre_savanico: str | None = None


class CompensacaoAmbiental(MongoBaseModel):
    collection_name: ClassVar[str] = "compensacoes_ambientais"

    id: ObjectIdStr | None = Field(default=None, alias="_id")
    uc_id: ObjectIdStr
    acao: str
    modalidade: str
    tipologia: str
    orgao_licenciador: str
    empreendedor: str
    empreendimento: str
    valores_financeiros: ValoresFinanceiros


class Fauna(MongoBaseModel):
    collection_name: ClassVar[str] = "fauna"

    id: ObjectIdStr | None = Field(default=None, alias="_id")
    ucs_ids: list[ObjectIdStr] | None = Field(default_factory=list)
    taxon: str
    grupo_avaliado: str
    categoria_validacao: str
    data_validacao: datetime
    presente_lista_oficial: bool
    biomas_ocorrencia: list[str] | None = Field(default_factory=list)


MAPPING_COLLECTIONS: dict[str, type[MongoBaseModel]] = {
    UnidadeConservacao.collection_name: UnidadeConservacao,
    PlanoManejo.collection_name: PlanoManejo,
    Queimada.collection_name: Queimada,
    Monitoramento.collection_name: Monitoramento,
    CompensacaoAmbiental.collection_name: CompensacaoAmbiental,
    Fauna.collection_name: Fauna,
}