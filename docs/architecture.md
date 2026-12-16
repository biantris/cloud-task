# Arquitetura do CloudTask GCP

Hoje, apps/frontend contém a aplicação Vue. O quadro em /tarefas usa uma API em memória. A busca fica no Pinia e a lista no TanStack Query.

## Próximos domínios

Organizar autenticação, organizações e projetos em features/auth, features/organizations e features/projects à medida que forem implementados. O quadro deve receber o contexto de projeto. Separar o cache por organização e projeto e limpar dados privados ao encerrar a sessão.

## Integração planejada

Substituir a implementação em features/tasks/api por um adaptador para Django REST Framework em /api/v1/tasks. Confirmar paginação, campos, status e autenticação com o backend antes da troca. Validar permissões no Django e persistir no PostgreSQL.

## Evolução prevista

1. Adicionar Django e PostgreSQL, depois Docker Compose, Redis e Celery.
2. Introduzir eventos com Pub/Sub e validar Kubernetes localmente com kind.
3. Provisionar via Terraform a VPC, GKE, Cloud SQL, Memorystore, Cloud Storage, Artifact Registry e Secret Manager. Servir o Vue com nginx e encaminhar /api ao Django pelo Ingress. Configurar fallback para index.html nas rotas da SPA.
4. Automatizar entrega com GitHub Actions e acompanhar métricas e logs com OpenTelemetry, Prometheus, Grafana e Cloud Monitoring. Medir carga antes de ajustar HPA, retentativas e filas de falha.
