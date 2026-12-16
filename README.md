<h1 align="center">☁️ CloudTask</h1>

<p align="center">
  <strong>Gestão de tarefas e projetos · Full stack · Cloud-native</strong><br>
  Um projeto em evolução da aplicação local à arquitetura distribuída no Google Cloud.
</p>

<p align="center">
  <img alt="Vue 3" src="https://img.shields.io/badge/Vue-3-42b883?style=flat-square&logo=vuedotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-5.9-3178c6?style=flat-square&logo=typescript&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.13-3776ab?style=flat-square&logo=python&logoColor=white">
  <img alt="Django" src="https://img.shields.io/badge/Django-5.2-092e20?style=flat-square&logo=django&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-17-4169e1?style=flat-square&logo=postgresql&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-Compose-2496ed?style=flat-square&logo=docker&logoColor=white">
</p>

<p align="center">
  <a href="#visão-geral">Visão geral</a> ·
  <a href="#arquitetura">Arquitetura</a> ·
  <a href="#executar-localmente">Executar</a> ·
  <a href="#api-rest">API REST</a> ·
  <a href="#qualidade-e-testes">Testes</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

> **Status: em desenvolvimento.** O quadro de tarefas, a API REST, a persistência no PostgreSQL e a configuração Docker Compose já foram implementados. Autenticação, gestão de organizações e projetos e implantação na nuvem ainda fazem parte do roadmap.

## Visão geral

O **CloudTask** é uma aplicação full stack voltada à gestão de tarefas, com uma arquitetura que evolui incrementalmente para uma plataforma de gerenciamento de projetos na nuvem. O objetivo é explorar, de forma prática, design de APIs, organização de código por domínio, persistência, testes, conteinerização e engenharia de software assistida por IA.

### Funcionalidades atuais

- [x] Quadro Kanban de três colunas: A fazer, Em andamento e Concluído.
- [x] Criação de tarefas com validação de título.
- [x] Busca de tarefas pelo título.
- [x] Alteração de status e movimentação entre colunas.
- [x] Modo demonstração independente do backend (dados em memória).
- [x] API REST com persistência em PostgreSQL.
- [x] Ambientes de execução com Docker Compose, Nginx e verificações de saúde.
- [ ] Autenticação, autorização e isolamento por organização/projeto.

## Stack tecnológica

| Camada | Tecnologias em uso |
| --- | --- |
| Frontend | Vue 3.5, TypeScript 5.9, Vite 7, Vue Router |
| Interface | Tailwind CSS 4 |
| Estado e dados | Pinia, TanStack Vue Query |
| Backend | Python 3.13, Django 5.2, Django REST Framework |
| Banco de dados | PostgreSQL 17, psycopg, Django ORM |
| Infraestrutura local | Docker, Docker Compose, Nginx |
| Qualidade | Vitest, Oxlint, vue-tsc, testes Django/DRF |
| Desenvolvimento | VS Code, Git, GitHub Copilot, Codex |

## Arquitetura

### Ambiente local

```mermaid
flowchart LR
    U["Navegador · Vue SPA"] <-->|HTTP 8080| W["web · Nginx"]
    W -->|"/api/ · HTTP interno 8000"| A["api · Django REST Framework"]
    A -->|Django ORM| D[("db · PostgreSQL 17")]
    D --- V[("Volume cloudtask_pg")]
```

No ambiente Docker Compose, o Nginx serve o build da SPA e encaminha as requisições de API ao Django. O backend aplica as migrações na inicialização e persiste os dados no PostgreSQL. Os serviços esperam suas dependências ficarem saudáveis antes de iniciar.

### Modos de execução

| Modo | Backend | Persistência | Quando usar |
| --- | --- | --- | --- |
| Demo | Adaptador em memória | Não; reinicia ao recarregar | Desenvolvimento rápido de interface |
| Desenvolvimento | Django no host + PostgreSQL no Docker | Sim | Trabalhar no frontend e backend com feedback rápido |
| Docker Compose | Vue/Nginx + Django + PostgreSQL | Sim | Testar toda a aplicação integrada |

A escolha do adaptador no frontend é feita por `VITE_TASKS_API=django`. Sem essa variável, a aplicação usa o modo demonstração. A busca fica no Pinia e os dados de tarefas são gerenciados pelo TanStack Query.

Consulte [docs/architecture.md](docs/architecture.md) para detalhes da evolução arquitetural.

## Executar localmente

Clone o repositório e acesse a raiz:

```bash
git clone https://github.com/biantris/cloud-task.git
cd cloud-task
```

### A. Aplicação completa com Docker Compose (recomendado)

**Pré-requisitos:** Git, Docker Engine/Desktop e Docker Compose v2 com suporte a `--wait`.

```bash
export POSTGRES_PASSWORD=cloudtask-local
docker compose up -d --build --wait
```

Abra **[http://127.0.0.1:8080/tarefas](http://127.0.0.1:8080/tarefas)**.

| Serviço | Endereço |
| --- | --- |
| web — Vue/Nginx | `http://127.0.0.1:8080` |
| API via Nginx | `http://127.0.0.1:8080/api/v1/tasks/` |
| api — Django | Porta 8000 na rede interna do Compose |
| db — PostgreSQL | `127.0.0.1:5432` |
O Redis fica na rede interna do Compose. A API mantém a lista de tarefas em cache por até 60 segundos e invalida a versão anterior depois de confirmar uma criação ou mudança de status no PostgreSQL. Ao rodar o Django no host sem `REDIS_URL`, a lista é consultada diretamente no banco.

O worker Celery usa o Redis como broker, no banco lógico 1. Ao mover um cartão para **Concluído**, o Django publica o trabalho após confirmar a mudança no PostgreSQL. O worker registra `task_completion_processed` com o ID do cartão. Veja a execução com `docker compose logs -f worker`. Aplicar **Concluído** a um cartão já concluído não publica outro trabalho. Se o broker estiver indisponível na hora da publicação, o cartão permanece concluído e o Django registra a falha. Ao rodar no host, a publicação só é habilitada quando `CELERY_BROKER_URL` está definida.

## Rodar Vue e Django no host

Comandos de operação:

```bash
docker compose ps
docker compose logs -f web api db
docker compose exec -T api python manage.py test tasks
docker compose down
```

O comando `down` para os serviços sem remover o volume de dados. Caso já exista um volume `cloudtask_pg`, utilize a senha configurada na primeira inicialização.

### B. Apenas o frontend (modo demonstração)

**Pré-requisitos:** Node.js 24 e npm.

```bash
npm ci
npm run dev
```

Acesse a URL exibida pelo Vite e navegue até `/tarefas`. Neste modo não é necessário iniciar o banco nem o backend, e as alterações são perdidas ao recarregar.

### C. Desenvolvimento full stack no host

**Pré-requisitos:** Node.js 24, npm, Python 3.13 (versão utilizada no container) e Docker Desktop/Engine.

**Terminal 1 — banco e backend:**

```bash
export POSTGRES_PASSWORD=cloudtask-local
export DJANGO_SECRET_KEY=cloudtask-local-dev-only

docker compose up -d --wait db
python3 -m venv .venv
.venv/bin/pip install -r apps/backend/requirements.txt
.venv/bin/python apps/backend/manage.py migrate
.venv/bin/python apps/backend/manage.py runserver 127.0.0.1:8000
```

**Terminal 2 — frontend:**

```bash
npm ci
VITE_TASKS_API=django npm run dev
```

O proxy do Vite encaminha `/api` para o Django. Os comandos acima usam sintaxe de shell macOS/Linux; no Windows, adapte a ativação do ambiente virtual e as variáveis ao PowerShell.

### Configuração de ambiente

| Variável | Uso |
| --- | --- |
| `POSTGRES_PASSWORD` | Obrigatória para subir os serviços do Compose. |
| `POSTGRES_HOST` | No container da API, o Compose configura o valor `db`. |
| `DJANGO_SECRET_KEY` | Chave do Django; o Compose possui um valor padrão exclusivo de desenvolvimento local. |
| `VITE_TASKS_API` | Use `django` para utilizar a API REST no frontend. |

> [!IMPORTANT]
> Os valores dos exemplos são apenas para desenvolvimento local. Não os reutilize em produção, não versione segredos e nunca exponha credenciais em variáveis `VITE_*`. A API ainda não possui autenticação ou isolamento por usuário.

## API REST

O endpoint base no Compose é `http://127.0.0.1:8080/api/v1/tasks/`. No modo host, utilize `http://127.0.0.1:8000/api/v1/tasks/`.

| Método | Rota | Comportamento |
| --- | --- | --- |
| `GET` | `/api/v1/tasks/` | Lista as tarefas (200) |
| `POST` | `/api/v1/tasks/` | Cria uma tarefa com status inicial `todo` (201) |
| `PATCH` | `/api/v1/tasks/{id}/` | Atualiza o status da tarefa (200) |

Uma tarefa retornada pela API tem a seguinte estrutura (exemplo ilustrativo):

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Configurar ambiente",
  "stage": "todo"
}
```

O campo `id` é um UUID gerado pelo backend. O título é obrigatório (até 255 caracteres); títulos vazios e status inválidos são rejeitados com HTTP 400.

| Valor de `stage` | Coluna |
| --- | --- |
| `todo` | A fazer |
| `doing` | Em andamento |
| `done` | Concluído |

### Testando com cURL

```bash
# Listar
curl http://127.0.0.1:8080/api/v1/tasks/

# Criar
curl -X POST http://127.0.0.1:8080/api/v1/tasks/ \
  -H 'Content-Type: application/json' \
  -d '{"title":"Configurar ambiente"}'

# Atualizar (substitua o ID pelo UUID retornado na criação)
TASK_ID="550e8400-e29b-41d4-a716-446655440000"
curl -X PATCH "http://127.0.0.1:8080/api/v1/tasks/${TASK_ID}/" \
  -H 'Content-Type: application/json' \
  -d '{"stage":"doing"}'
```

## Estrutura do repositório

```text
cloud-task/
├── apps/
│   ├── backend/
│   │   ├── config/                 # Configurações e rotas Django
│   │   ├── tasks/                  # Modelos, views, testes e migrações
│   │   ├── manage.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── frontend/
│       ├── src/features/tasks/     # Módulo de tarefas e seus testes
│       ├── vite.config.ts
│       ├── nginx.conf
│       ├── package.json
│       └── Dockerfile
├── docs/
│   ├── architecture.md            # Arquitetura e evolução para GCP
│   └── task-plan.md               # Plano e critérios de aceite
├── .agents/skills/                # Skills de planejamento e revisão
├── .codex/agents/                 # Perfis de agentes
├── .github/                       # Instruções do Copilot
├── .vscode/                       # Tarefas e recomendações do editor
├── AGENTS.md                      # Convenções do projeto
├── compose.yaml                   # Serviços locais e volume de dados
└── package.json                   # Comandos do workspace npm
```

## Qualidade e testes

Na raiz, após executar `npm ci`:

```bash
npm run lint
npm test
npm run build
```

| Comando | Objetivo |
| --- | --- |
| `npm run lint` | Análise estática com Oxlint |
| `npm test` | Testes automatizados com Vitest |
| `npm run build` | Verificação de tipos e geração do build em `apps/frontend/dist` |

Também é possível selecionar **Tasks → Run Task → CloudTask validar** no VS Code.

Para validar a API com os serviços do Compose ativos:

```bash
docker compose exec -T api python manage.py test tasks
```

No modo host, mantendo as variáveis de ambiente do backend:

```bash
.venv/bin/python apps/backend/manage.py test tasks
```

Os testes da API cobrem criação, listagem, mudança de status, persistência e entradas inválidas. Para a validação manual da interface, verifique criação, busca, mudança de coluna e recarga nos dois modos; a revisão de teclado e largura de 360 px permanece pendente conforme o [plano de tarefas](docs/task-plan.md).

## Desenvolvimento assistido por IA

O projeto utiliza um fluxo de trabalho com responsabilidades separadas para planejamento, implementação e revisão. O objetivo é melhorar a qualidade das entregas e reduzir retrabalho, sem substituir a validação técnica humana.

```mermaid
flowchart LR
    P["Codex · Planejar"] --> T["Plano e critérios de aceite"]
    T --> I["Copilot · Implementar"]
    I --> Q["Lint · Testes · Build"]
    Q --> R["Codex · Revisar"]
    R --> H["Validação humana"]
```

1. **Planejar (Codex):** use `$cloudtask-plan Planeje um filtro por status e registre os critérios em docs/task-plan.md`.
2. **Implementar (Copilot Chat):** selecione **CloudTask Developer** e solicite: `Implemente o plano ativo e execute as verificações da raiz`.
3. **Revisar (Codex):** use `$cloudtask-review Revise a entrega contra o plano e liste os riscos por gravidade`.
4. **Validar:** confira os critérios de aceite, execute os testes e revise decisões de arquitetura e regras de negócio antes do commit.

Os subagentes `cloudtask_plan` e `cloudtask_review`, configurados em [.codex/agents/](.codex/agents/), são de leitura e podem ser solicitados explicitamente para analisar arquivos ou revisar mudanças. O agente principal registra o plano. Utilize somente um agente por vez para editar o mesmo arquivo; sem histórico Git, indique os arquivos ou a versão de referência para a revisão.

**Documentação de apoio:** [AGENTS.md](AGENTS.md) · [Regras do frontend](apps/frontend/AGENTS.md) · [Skills](.agents/skills/) · [Instruções Copilot](.github/copilot-instructions.md) · [Instruções específicas](.github/instructions/) · [Plano ativo](docs/task-plan.md)

## Roadmap

A evolução é incremental: primeiro assegurar a base do produto, depois adicionar integrações e infraestrutura distribuída.

| Etapa | Escopo | Status |
| --- | --- | --- |
| 01 — Frontend | Quadro local, filtros, estado e testes | Implementado |
| 02 — API e banco | Django REST Framework e PostgreSQL | Implementado |
| 03 — Ambiente local | Docker Compose, Nginx, migrações e health checks | Implementado |
| 04 — Produto | Autenticação, organizações, projetos, permissões e paginação | Planejado |
| 05 — Processamento assíncrono | Redis, Celery e eventos com Pub/Sub | Planejado |
| 06 — Cloud & IaC | Kubernetes com kind, Terraform, GKE, Cloud SQL, Memorystore, Cloud Storage, Artifact Registry e Secret Manager | Planejado |
| 07 — Entrega e observabilidade | GitHub Actions, OpenTelemetry, Prometheus, Grafana, Cloud Monitoring e testes de carga | Planejado |

A implantação no Google Cloud, a divisão em serviços e a automação de entrega fazem parte da arquitetura alvo, não do ambiente atual.

## Solução de problemas

| Sintoma | O que conferir |
| --- | --- |
| Compose informa falta de `POSTGRES_PASSWORD` | Exporte a variável no terminal antes de executar comandos do Compose. |
| Falha na conexão com o banco | Confira `docker compose ps`, os logs de `db` e se a senha corresponde à usada ao criar o volume. |
| Porta 5432 ou 8080 ocupada | Verifique se outro serviço local já está usando a porta e libere-a ou ajuste o mapeamento. |
| Dados desaparecem ao recarregar | Verifique se está no modo demonstração; use o modo Django para persistência. |
| Erro ao consultar a API | Confira `docker compose logs api` ou se o Django está acessível na porta 8000 no modo host. |

---

<p align="center">
  Desenvolvido por <a href="https://github.com/biantris">Beatriz Oliveira</a> ·
  <a href="https://github.com/biantris/cloud-task/issues">Issues</a> ·
  <a href="docs/architecture.md">Arquitetura</a>
</p>
