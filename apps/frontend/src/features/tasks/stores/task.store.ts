import { defineStore } from 'pinia'

export const useTaskStore = defineStore('taskFilters', {
  state: () => ({ search: '' }),
})
