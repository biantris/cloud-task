import { expect, it } from 'vitest'
import { createDemoApi } from './tasks.api'

it('cria uma tarefa e muda seu status sem alterar a lista anterior', async () => {
  const api = createDemoApi()
  await api.add('  Testar  ')
  const task = (await api.list()).at(-1)!
  expect(task).toMatchObject({ title: 'Testar', stage: 'todo' })
  await api.move(task.id, 'done')
  expect((await api.list()).at(-1)?.stage).toBe('done')
  expect(task.stage).toBe('todo')
})

it('rejeita títulos vazios e tarefas inexistentes', async () => {
  const api = createDemoApi()
  await expect(api.add('  ')).rejects.toThrow()
  await expect(api.move('ausente', 'done')).rejects.toThrow()
})
