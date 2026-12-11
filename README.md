# Unidades de Conservação: API de Dados Abertos

> Uma API para explorar dados abertos sobre unidades de conservação federais e temas relacionados, como manejo, queimadas, monitoramento, compensações ambientais e fauna.

## Integrantes

Contribuidores identificados no histórico do repositório:

- Isaque Vitoriano
- Matheus Eugênio
- José Mayson

## Problema e objetivo

As informações sobre conservação ambientais estão espalhadas por diferentes conjuntos de dados e formatos. Isso torna mais difícil cruzar dados e fazer análises. Este projeto reúne essas informações no MongoDB e oferece uma API REST, construída com FastAPI, para consultar, filtrar e atualizar os registros.

O projeto mostra como coletar, preparar e armazenar dados abertos. Também demonstra a modelagem de documentos relacionados no MongoDB e a criação de endpoints com validação, filtros, paginação e agregações.

## Navegação

- [Fontes dos dados](#fontes-dos-dados)
- [Tecnologias e organização](#tecnologias-e-organização)
- [Modelo de dados](#modelo-de-dados)
- [Decisões de modelagem](#decisões-de-modelagem)
- [Instalação e configuração](#instalação-e-configuração)
- [Execução e documentação](#execução-e-documentação)
- [Endpoints e exemplos de consultas](#endpoints-e-exemplos-de-consultas)
- [Limitações conhecidas](#limitações-conhecidas)

## Fontes dos dados

Os arquivos de dados que acompanham o projeto estão em [`dados/`](./dados/), em arquivos ZIP com planilhas CSV. Os nomes dos arquivos de origem indicam a versão utilizada. Para consultar dados mais recentes, acesse os portais oficiais listados abaixo.

| Conjunto utilizado | Arquivo no projeto | Fonte de origem |
|---|---|---|
| Cadastro Nacional de Unidades de Conservação (CNUC) | `cnuc.zip` (`cnuc_2026_07`) | [Base de Dados das CNUC](https://dados.gov.br/dados/conjuntos-dados/unidadesdeconservacao)|
| Planos de manejo | `planos_manejo.zip` (arquivo de acompanhamento de novembro de 2025) | [Base de Dados dos Planos de Manejo](https://dados.gov.br/dados/conjuntos-dados/planos-de-manejo-de-unidades-de-conservacao-federais) |
| Áreas atingidas por fogo e manejo do fogo | `queimadas.zip` (planilha histórica, 2025) | [Base de Dados das Àreas Antingas](https://dados.gov.br/dados/conjuntos-dados/areas-queimadas-em-unidades-de-conservacao-federais) |
| Programa Monitora | `monitoramentos.zip` | [Base de Dados dos Programas de Monitoria](https://dados.gov.br/dados/conjuntos-dados/monitoramento-da-biodiversidade-em-unidades-de-conservacao-federais) |
| Compensações ambientais | `compensacoes_ambientais.zip` (consolidação de 05/11/2025) | [Base de Dados das Compensações Ambientais](https://dados.gov.br/dados/conjuntos-dados/recursos-de-compensacao-ambiental-para-unidades-de-conservacao-federais) |
| Espécies da fauna em UCs federais | `fauna.zip` (relatório SALVE de 26/11/2025) | [Base de Dados das Espécies de Fauna](https://dados.gov.br/dados/conjuntos-dados/especies-da-fauna-em-unidades-de-conservacao-federais) |

O processo ETL lê os arquivos que já estão no repositório. Ele não baixa dados novos dos portais.

## Tecnologias e organização

- **Python:** linguagem da API e do processo ETL.
- **FastAPI:** criação da API REST e da documentação OpenAPI.
- **MongoDB:** armazenamento dos dados em documentos.
- **Motor:** conexão assíncrona da API com o MongoDB. O ETL usa **PyMongo**.
- **Pydantic** e **pydantic-settings:** validação das entradas e configuração por variáveis de ambiente.
- **Uvicorn:** servidor ASGI que executa a aplicação.
- **Matplotlib:** criação das respostas gráficas em PNG.

```text
app/
  crud/       consultas e operações MongoDB
  models/     modelos Pydantic e nomes das coleções
  schemas/    modelos de entrada para criação de documentos
  routers/    rotas da API
  services/   geração de gráficos
  utils/      utilitários
  database.py conexão e ciclo de vida do MongoDB
  main.py     criação da aplicação e registro dos routers
config/       configurações e logging
dados/        arquivos ZIP de dados de origem
scripts/      transformação, limpeza e carga dos dados
requirements.txt
.env.example
```

## Modelo de dados

Cada registro é armazenado como documento BSON com `_id` do tipo `ObjectId`. Os nomes abaixo correspondem às coleções e aos campos definidos nos modelos da aplicação.

| Coleção | Atributos principais | Relacionamento |
|---|---|---|
| `unidades_conservacao` | `codigo_cnuc`, `nome`, `esfera_administrativa`, `categoria_manejo`, `ato_criacao`, `area_estimada_ha`, `localizacao`, `bioma_declarado`, `orgao_gestor`, `nucleo_gestao_integrada`, `gerencia_regional`, `reserva_biosfera` | Documento central referenciado pelas demais coleções. |
| `planos_manejo` | `uc_id`, `possui_plano`, `numero_processo_aprovacao`, `data_portaria_aprovacao`, `portaria_aprovacao`, `numero_processo_revisao`, `data_portaria_ultima_revisao` | `uc_id` referencia `unidades_conservacao._id` (uma UC pode estar relacionada a registros de plano). |
| `queimadas` | `uc_id`, `aceiro_ha`, `queima_prescrita_ha`, `queima_controlada_ha`, `total_manejo_ha`, `total_incendio_ha`, `presenca_indigenas_isolados` | `uc_id` referencia `unidades_conservacao._id`. |
| `monitoramentos` | `uc_id`, `coordenacao_regional_icmbio`, `programa_monitora`, `projetos_especiais`, `subprograma_terrestre`, `componente_florestal_alvo_global`, `componente_campestre_savanico` | `uc_id` referencia `unidades_conservacao._id`. |
| `compensacoes_ambientais` | `uc_id`, `acao`, `modalidade`, `tipologia`, `orgao_licenciador`, `empreendedor`, `empreendimento`, `valores_financeiros` | `uc_id` referencia `unidades_conservacao._id`. |
| `fauna` | `ucs_ids`, `taxon`, `grupo_avaliado`, `categoria_validacao`, `data_validacao`, `presente_lista_oficial`, `biomas_ocorrencia` | `ucs_ids` contém referências a uma ou mais UCs e associa cada espécie às unidades onde ocorre. |

Alguns campos agrupam informações relacionadas dentro do próprio documento. `categoria_manejo` contém `sigla`, `nomenclatura_nacional` e `grupo`. `ato_criacao` reúne `ano` e `instrumento`, enquanto `localizacao` guarda as listas `ufs` e `municipios`. Em compensações, `valores_financeiros` reúne os valores `destinado`, `em_execucao`, `disponivel` e `executado`.

Durante o ETL, o código CNUC e os nomes normalizados ajudam a encontrar as unidades de conservação correspondentes e criar as referências `ObjectId`. Nas respostas da API, esses identificadores aparecem como strings JSON.

Os schemas de criação ficam separados dos modelos usados para persistência. Eles recebem os IDs relacionados como strings e os convertem para `ObjectId` antes de salvar os documentos no MongoDB.

### Relacionamentos

```mermaid
flowchart LR
  UC[unidades_conservacao]
  UC -->|uc_id| PM[planos_manejo]
  UC -->|uc_id| Q[queimadas]
  UC -->|uc_id| M[monitoramentos]
  UC -->|uc_id| CA[compensacoes_ambientais]
  UC <-->|ucs_ids| F[fauna]
```

## Decisões de modelagem

- **Documentos incorporados** são usados para atributos pequenos e consultados junto com a UC (categoria, ato de criação e localização) e para agrupar os valores financeiros de uma compensação. Isso mantém os dados relacionados acessíveis no mesmo documento.
- **Coleções separadas e referências por `ObjectId`** representam planos, registros de fogo, monitoramentos e compensações, que têm atributos próprios e podem ser consultados ou atualizados independentemente.
- **Lista de referências em `fauna.ucs_ids`** representa uma espécie associada a diversas UCs sem duplicar os atributos taxonômicos. As agregações usam `$unwind` e `$lookup` para analisar essas relações.
- **Códigos e nomes de origem** ajudam o ETL a relacionar os registros das planilhas. Depois da carga, as coleções se relacionam pelo `_id` do MongoDB.

No preparo dos dados, o script normaliza nomes de colunas e textos, converte números, datas e valores booleanos, separa campos multivalorados em listas e descarta registros dependentes de uma UC que não foi localizada (a lista de UCs em fauna pode ficar vazia).

## Instalação e configuração

Requisitos: **Python 3.10 ou superior**, acesso a uma instância MongoDB (local ou Atlas) e os arquivos de dados incluídos no repositório.

### 1. Criar e ativar um ambiente virtual

Windows PowerShell:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar as dependências

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Configurar o MongoDB

Crie o arquivo local `.env` a partir do exemplo:

```powershell
Copy-Item .env.example .env
```

No Linux/macOS, use `cp .env.example .env`. Escolha uma das opções abaixo para conectar a aplicação ao MongoDB.

#### Opção A: MongoDB Atlas

Para acessar o Atlas já usado pelo projeto, não crie outro cluster. Solicite à equipe responsável a URI do banco e as credenciais de acesso por um canal privado. A equipe também precisa autorizar o endereço IP da máquina no Atlas.

1. Copie a URI e o nome do banco recebidos da equipe.
2. No `.env`, configure `MONGO_URI` com a URI completa e `MONGO_DB_NAME` com o nome do banco:

   ```dotenv
   MONGO_URI=<URI_FORNECIDA_PELA_EQUIPE>
   MONGO_DB_NAME=unidade_conservacao_db
   ```

OBS. Substitua <USER> e <PASSWORD> pelas suas credenciais
3. Para visualizar os dados no Compass, crie uma nova conexão e cole a mesma URI. Não salve nem compartilhe as credenciais em arquivos públicos.

#### Opção B: MongoDB local

1. Instale o [MongoDB Community Server](https://www.mongodb.com/try/download/community) na própria máquina e inicie o serviço do MongoDB. O [MongoDB Compass](https://www.mongodb.com/try/download/compass) é opcional e serve para visualizar os dados. Ele não substitui o servidor.
2. No Compass, conecte-se usando `mongodb://localhost:27017`. Essa URI aponta para o MongoDB em execução na mesma máquina.
3. No `.env`, configure a mesma URI para a aplicação:

   ```dotenv
   MONGO_URI=mongodb://localhost:27017
   MONGO_DB_NAME=unidade_conservacao_db
   ```

   No Windows, se o serviço não iniciar automaticamente, abra o PowerShell como administrador e execute `Start-Service MongoDB`.

No restante do arquivo `.env`, mantenha as configurações abaixo:

```dotenv
MONGO_MIN_POOL_SIZE=10
MONGO_MAX_POOL_SIZE=50
MONGO_TIMEOUT_MS=5000
ENVIRONMENT=development
APP_PORT=8000
```

Não publique credenciais nem o arquivo `.env`. Com MongoDB local, cada pessoa terá seu próprio banco e precisará carregar os dados na própria máquina.

## Execução e documentação

Se a base compartilhada do Atlas já estiver carregada, não execute o ETL. Basta iniciar a API:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Para carregar os arquivos locais em um MongoDB local ou em uma base que você controla, execute o ETL antes de iniciar a API:

```bash
python -m scripts.uc_transformacao
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Antes de executar a carga, confira o [aviso sobre substituição de dados](#limitações-conhecidas).

Com o servidor ativo:

- [Swagger UI (`/docs`)](http://127.0.0.1:8000/docs): explore e execute os endpoints no navegador.
- [ReDoc (`/redoc`)](http://127.0.0.1:8000/redoc): consulte a especificação da API.

## Endpoints e exemplos de consultas

Os routers são agrupados por recurso:

| Prefixo | Operações/consultas disponíveis |
|---|---|
| `/unidades-conservacao` | Criar, listar, buscar por ID, filtrar e atualizar campos. |
| `/planos-manejo` | Criar, listar, filtrar, buscar por períodos de aprovação/revisão e atualizar campos. |
| `/queimadas` | Criar, listar, filtrar, buscar por ID e atualizar campos. |
| `/monitoramentos` | Criar, listar, filtrar, buscar por ID e atualizar campos. |
| `/compensacoes-ambientais` | Criar, listar, filtrar, buscar por ID e atualizar campos. |
| `/faunas` | Criar, listar, filtrar, buscar por período de validação e atualizar campos. |
| `/estatisticas` | Agregações por bioma, planos de manejo, queimadas, programa de monitoramento, modalidade e categoria de fauna. |
| `/visualizacoes` | Ranking de UCs, alertas de incêndio, queimadas por bioma, biodiversidade ameaçada e versões gráficas PNG. |

### Filtrar unidades de conservação

```http
GET /unidades-conservacao/filtro?bioma=Mata%20Atl%C3%A2ntica&uf=SP&area_min=1000&ano_min=2000
```

Todos os parâmetros são opcionais. A resposta traz as UCs que correspondem aos filtros. Nas listagens, você também pode controlar a paginação com `skip` e `limit`:

```http
GET /unidades-conservacao/?skip=0&limit=10
```

### Agregar UCs por bioma

```http
GET /estatisticas/unidades-conservacao-por-bioma
```

A consulta usa um pipeline MongoDB (`$match`, `$group` e `$sort`) e retorna contagem e área por bioma. Exemplo do primeiro resultado obtido ao processar os arquivos versionados em `dados/`:

```json
{
  "_id": "Área Marinha",
  "total_unidades_conservacao": 72,
  "area_total_ha": 94490404.97
}
```

O endpoint também retorna `area_media_ha`. O exemplo mostra apenas parte da resposta. Os valores e a ordem podem mudar quando os dados de origem forem atualizados.

### Ranking das maiores UCs

```http
GET /visualizacoes/maiores-ucs?bioma=Área%20Marinha&limit=3
```

O ranking filtra pelo bioma, ordena as unidades pela área estimada e retorna a quantidade solicitada. Nos dados incluídos, a primeira colocada é a APA do Arquipélago de São Pedro e São Paulo, com `area_estimada_ha` de `40705236.0`. A resposta contém os documentos das UCs. Para receber um gráfico PNG com os mesmos filtros, use `/visualizacoes/maiores-ucs/grafico`.

### Outros exemplos de consultas avançadas

```http
GET /visualizacoes/alerta-incendios?limite_incendio_ha=1000&limit=10
GET /visualizacoes/queimadas-por-bioma
GET /visualizacoes/biodiversidade-ameacada?limit=10
GET /estatisticas/compensacoes-por-modalidade
```

As consultas analíticas combinam operadores como `$match`, `$group`, `$sum`, `$avg`, `$sort`, `$lookup`, `$unwind` e `$project`. Os resultados dependem do estado e da versão dos dados carregados no MongoDB.

## Limitações conhecidas

- **Atenção:** o ETL substitui os documentos existentes nas coleções de destino que recebem dados (`delete_many({})` seguido de nova inserção). Faça backup antes de executá-lo em um banco com dados que queira preservar. A API não executa o ETL automaticamente ao iniciar.
- A paginação com `skip` e `limit` está disponível nas listagens e em alguns rankings. Nem todos os filtros aceitam paginação.
- Os rankings e algumas agregações ordenam os resultados. As listagens ainda não têm um parâmetro genérico de ordenação.
- A API depende de uma conexão MongoDB válida durante a inicialização.
