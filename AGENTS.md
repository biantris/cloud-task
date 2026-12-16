# CloudTask GCP

Leia README.md e docs/task-plan.md. Para Vue, consulte apps/frontend/AGENTS.md.
O escopo atual inclui o front-end e a API local de tarefas. A evolução para GCP está em docs/architecture.md.

- Delimite a tarefa pelos critérios de aceite. Registre dúvidas que afetem a regra de negócio.
- No fluxo em dupla, Codex planeja e revisa. Copilot implementa. Evite duas edições simultâneas no mesmo arquivo.
- Reutilize componentes e padrões existentes. Preserve mudanças locais e não exponha segredos em variáveis VITE_*.
- Valide mudanças de código com npm run lint, npm test e npm run build na raiz. Relate falhas e verificações pendentes.
- Ao revisar, priorize regressões reproduzíveis e cite arquivo, linha, impacto e correção. Em revisões sem pedido de edição, preserve os arquivos.

## Raiz do projeto

- A única raiz do CloudTask é `/Users/beatrizoliveira/Desktop/dev/cloud-task`.
- Confira `git rev-parse --show-toplevel` antes de editar. Se a sessão estiver aberta em outra pasta, use a raiz canônica ou peça para reabrir o workspace se o acesso estiver bloqueado.
- Para este e outros projetos, reutilize a raiz Git indicada pela Beatriz. Não crie outro diretório raiz, cópia, clone, repositório ou worktree em paralelo sem pedido explícito.
