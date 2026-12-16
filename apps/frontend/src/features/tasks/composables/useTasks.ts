import { useMutation, useQuery, useQueryClient } from '@tanstack/vue-query'
import { tasksApi, usesBackend } from '../api/tasks.api'
import type { Stage } from '../types/task'

export function useTasks() {
  const client = useQueryClient()
  const queryKey = ['tasks', usesBackend ? 'django' : 'demo']
  const refresh = () => client.invalidateQueries({ queryKey })
  const query = useQuery({ queryKey, queryFn: tasksApi.list })
  const add = useMutation({ mutationFn: tasksApi.add, onSuccess: refresh })
  const move = useMutation({
    mutationFn: ({ id, stage }: { id: string, stage: Stage }) => tasksApi.move(id, stage),
    onSuccess: refresh,
  })
  return { query, add, move }
}
