import type { Stage, Task } from '../types/task'

export function createDemoApi() {
  const tasks: Task[] = [
    { id: '1', title: 'Definir permissões do projeto', stage: 'todo' },
    { id: '2', title: 'Revisar quadro de tarefas', stage: 'doing' },
    { id: '3', title: 'Organizar o front-end', stage: 'done' },
  ]

  return {
    async list() {
      return structuredClone(tasks)
    },
    async add(title: string) {
      if (!title.trim()) throw new Error('Informe um título.')
      tasks.push({ id: crypto.randomUUID(), title: title.trim(), stage: 'todo' })
    },
    async move(id: string, stage: Stage) {
      const task = tasks.find(item => item.id === id)
      if (!task) throw new Error('Tarefa não encontrada.')
      task.stage = stage
    },
  }
}

export const tasksApi = createDemoApi()
