<script setup lang="ts">
import { stages, type Stage, type Task } from '../types/task'
defineProps<{ task: Task; busy: boolean }>()
defineEmits<{ move: [stage: Stage] }>()
</script>

<template>
  <article class="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
    <h3 class="mb-4 font-medium wrap-anywhere">{{ task.title }}</h3>
    <select class="max-w-full rounded-lg bg-slate-100 p-2 text-sm"
      :aria-label="'Status de ' + task.title" :value="task.stage" :disabled="busy"
      @change="$emit('move', ($event.target as HTMLSelectElement).value as Stage)">
      <option v-for="(label, key) in stages" :key="key" :value="key">{{ label }}</option>
    </select>
  </article>
</template>
