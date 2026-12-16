export const stages = { todo: 'A fazer', doing: 'Em andamento', done: 'Concluído' }
export type Stage = keyof typeof stages
export interface Task {
  id: string
  title: string
  stage: Stage
}
