# CloudTask GCP

Front-end de gestão de projetos em Vue 3, TypeScript e Vite. O quadro local permite criar, buscar e mover tarefas. Os dados ficam em memória até recarregar a página.

## Executar

Abra a raiz no VS Code com Node.js 24 e npm. Na primeira instalação, execute `npm ci`. Inicie com `npm run dev` e abra o endereço exibido pelo Vite. A rota inicial leva a `/tarefas`.

Rode `npm run lint`, `npm test` e `npm run build` ou selecione **Tasks → Run Task → CloudTask validar**. O build verifica tipos e grava a aplicação em `apps/frontend/dist`.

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
