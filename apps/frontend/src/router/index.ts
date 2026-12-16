import { createRouter, createWebHistory } from 'vue-router'

export const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/tarefas' },
    { path: '/tarefas', component: () => import('../features/tasks/views/TasksView.vue') },
    { path: '/:pathMatch(.*)*', redirect: '/tarefas' },
  ],
})
