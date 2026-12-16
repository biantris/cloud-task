# CloudTask GCP

Front-end de gestão de projetos em Vue 3, TypeScript e Vite. O quadro local permite criar, buscar e mover tarefas. Os dados ficam em memória até recarregar a página.

## Executar

Abra a raiz no VS Code com Node.js 24 e npm. Na primeira instalação, execute `npm ci`. Inicie com `npm run dev` e abra o endereço exibido pelo Vite. A rota inicial leva a `/tarefas`.

Rode `npm run lint`, `npm test` e `npm run build` ou selecione **Tasks → Run Task → CloudTask validar**. O build verifica tipos e grava a aplicação em `apps/frontend/dist`.

## Rodar tudo com Docker Compose

Com o Docker Desktop aberto, execute na raiz:

```bash
export POSTGRES_PASSWORD=cloudtask-local
docker compose up -d --build --wait
docker compose exec -T api python manage.py test tasks
```

Abra o quadro em http://127.0.0.1:8080/tarefas. O Nginx serve o Vue e encaminha as chamadas para o Django. O Django aplica as migrações na inicialização e usa o volume `cloudtask_pg` para persistência. Use a senha já configurada se o volume existir.

## Rodar Vue e Django no host

Com Docker Desktop aberto, execute na raiz:

```bash
export POSTGRES_PASSWORD=cloudtask-local
export DJANGO_SECRET_KEY=cloudtask-local-dev-only
docker compose up -d --wait db
python3 -m venv .venv
.venv/bin/pip install -r apps/backend/requirements.txt
.venv/bin/python apps/backend/manage.py migrate
.venv/bin/python apps/backend/manage.py test tasks
.venv/bin/python apps/backend/manage.py runserver 127.0.0.1:8000
```

Em outro terminal, rode `VITE_TASKS_API=django npm run dev`. O Vite encaminha `/api` para o Django, e as tarefas ficam no volume do PostgreSQL. A API desta etapa é local e ainda não tem autenticação, organizações ou projetos. Sem a variável, o front-end abre a demonstração em memória.

## Onde trabalhar

- [Arquitetura e evolução para GCP](docs/architecture.md) descreve a integração futura com Django REST Framework.
- [Módulo de tarefas](apps/frontend/src/features/tasks) contém a API local, testes, componentes, composables, tipos, filtros e página.
- [Regras comuns](AGENTS.md) e [regras Vue](apps/frontend/AGENTS.md) orientam os agentes. O Copilot também recebe instruções em `.github/copilot-instructions.md` e `.github/instructions/`.

## Fluxo no VS Code

Abra as recomendações de extensões do workspace e escolha as que deseja ativar. Use um agente por vez para editar o mesmo arquivo.

1. No Codex, peça `$cloudtask-plan Planeje um filtro por status e registre os critérios em docs/task-plan.md`.
2. Confira o [plano](docs/task-plan.md). No Copilot Chat, selecione **CloudTask Developer** e peça `Implemente o plano ativo e execute as verificações da raiz`.
3. No Codex, peça `$cloudtask-review Revise a entrega contra o plano e liste os riscos por gravidade`.

As skills ficam em `.agents/skills/`. Para delegar uma análise no Codex, peça explicitamente `Use o subagente cloudtask_plan para mapear os arquivos afetados` ou `Use cloudtask_review para revisar a alteração`. Os perfis em `.codex/agents/` são de leitura. O agente principal registra o plano. Sem histórico Git, informe os arquivos a comparar ou a versão de referência.
