<script setup lang="ts">
import { usesBackend } from './features/tasks/api/tasks.api'
</script>

<template>
  <header class="border-b border-slate-200 bg-white">
    <div class="mx-auto flex max-w-6xl items-center gap-3 px-6 py-5">
      <span aria-hidden="true" class="rounded-xl bg-indigo-600 px-3 py-1 text-xl text-white">✓</span>
      <strong class="text-xl tracking-tight">CloudTask GCP</strong>
      <span class="ml-auto text-sm text-slate-600">{{ usesBackend ? 'Banco local' : 'Demo local' }}</span>
    </div>
  </header>
  <main class="mx-auto max-w-6xl px-6 py-10"><RouterView /></main>
</template>
