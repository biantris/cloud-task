<script setup lang="ts">
import { computed, ref } from 'vue'
import { usesBackend } from '../api/tasks.api'
import TaskCard from '../components/TaskCard.vue'
import { useTasks } from '../composables/useTasks'
import { useTaskStore } from '../stores/task.store'
import { stages } from '../types/task'

const filters = useTaskStore()
const title = ref('')
const { query, add, move } = useTasks()
const { data, isPending, isError } = query
const visible = computed(() => data.value?.filter(task =>
  task.title.toLowerCase().includes(filters.search.trim().toLowerCase())
) ?? [])

function submit() {
  if (!title.value.trim()) return
  add.mutate(title.value, { onSuccess: () => {
    title.value = ''
    filters.search = ''
  } })
}
</script>

<template>
  <h1 class="text-3xl font-bold tracking-tight">Quadro de tarefas</h1>
  <p v-if="!usesBackend" class="mt-2 text-slate-600">Ao recarregar a página, o quadro volta aos exemplos iniciais.</p>
  <div class="my-8 flex flex-wrap justify-between gap-4">
    <form class="flex min-w-0 flex-wrap gap-2" @submit.prevent="submit">
      <input v-model="title" aria-label="Título da tarefa" placeholder="Nova tarefa" required maxlength="255"
        :disabled="add.isPending.value" class="min-w-0 rounded-lg border border-slate-300 bg-white px-4 py-2">
      <button class="rounded-lg bg-indigo-600 px-4 py-2 font-semibold text-white disabled:opacity-60"
        :disabled="!title.trim() || add.isPending.value">+ Adicionar</button>
    </form>
    <input v-model="filters.search" type="search" aria-label="Buscar tarefas" placeholder="Buscar tarefas"
      class="min-w-0 rounded-lg border border-slate-300 bg-white px-4 py-2">
  </div>
  <p v-if="isPending" role="status">Carregando tarefas…</p>
  <p v-else-if="isError" role="alert">Erro ao carregar o quadro. <button @click="query.refetch()">Tentar novamente</button></p>
  <div v-else class="grid gap-5 md:grid-cols-3">
    <section v-for="(label, key) in stages" :key="key" class="min-w-0 space-y-3 rounded-2xl bg-slate-200/60 p-4">
      <h2 class="flex items-center gap-2 font-semibold">
        <span class="size-2.5 rounded-full" :class="{todo:'bg-slate-500', doing:'bg-indigo-500', done:'bg-emerald-600'}[key]" />
        {{ label }}
      </h2>
      <TaskCard v-for="task in visible.filter(t => t.stage === key)" :key="task.id"
        :task="task" :busy="move.isPending.value" @move="move.mutate({ id: task.id, stage: $event })" />
      <p v-if="!visible.some(t => t.stage === key)" class="text-sm text-slate-600">Nenhuma tarefa</p>
    </section>
  </div>
  <p v-if="add.isError.value || move.isError.value" role="alert">Não foi possível salvar. Tente novamente.</p>
</template>
