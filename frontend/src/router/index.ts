import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import About from '../views/About.vue'
import Project from '../views/Project.vue'

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/about', name: 'About', component: About },
  { path: '/project/:id', name: 'Project', component: Project, props: true }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
