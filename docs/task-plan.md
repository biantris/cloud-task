# Quadro local de tarefas

## Etapa atual — persistência local

- Listar e criar tarefas pela API Django, com validação de título e status inicial A fazer.
- Atualizar o status e recuperar a alteração em nova consulta ao PostgreSQL.
- Manter a demonstração disponível quando VITE_TASKS_API não estiver configurada.
- Validar migrações e testes da API antes de avançar para serviços assíncronos.

Implementação inicial concluída. O teste funcional no navegador confirmou criação, busca, mudança de coluna, rejeição de títulos em branco e recarga. A revisão de teclado e de largura de 360 px continua pendente.

## Escopo e aceite

- A rota /tarefas deve mostrar três colunas e os exemplos locais.
- Um título válido cria uma tarefa em A fazer. Espaços isolados são inválidos.
- Buscar pelo título mantém o estado das tarefas. Mudar o status desloca o cartão para outra coluna.
- Recarregar restaura a demonstração. Autenticação e persistência ficam fora desta entrega.

## Verificação

Em apps/frontend/src/features/tasks, os testes da API cobrem criação, transição e entradas inválidas. No navegador, verificar busca, teclado, largura de 360 px e recarga. Executar lint, testes e build na raiz.

Para a próxima tarefa, substituir este plano pelo objetivo, limites, critérios verificáveis, arquivos afetados, riscos e testes da nova entrega.
