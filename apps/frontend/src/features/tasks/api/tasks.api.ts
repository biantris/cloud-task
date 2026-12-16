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

export const usesBackend = import.meta.env.VITE_TASKS_API === 'django'

async function request(path = '', options?: RequestInit) {
  const response = await fetch(`/api/v1/tasks/${path}`, options)
  if (!response.ok) throw new Error(`Falha na API (${response.status}).`)
  return response
}

export const tasksApi = usesBackend ? {
  async list(): Promise<Task[]> {
    return (await request()).json()
  },
  async add(title: string) {
    await request('', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title }),
    })
  },
  async move(id: string, stage: Stage) {
    await request(`${encodeURIComponent(id)}/`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ stage }),
    })
  },
} : createDemoApi()
