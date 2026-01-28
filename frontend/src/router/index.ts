import { createRouter, createWebHistory } from '@ionic/vue-router'
import { RouteRecordRaw } from 'vue-router'
import HomePage from '../views/HomePage.vue'
import LoginPage from '../views/LoginPage.vue'
import PerfilPage from '@/views/PerfilPage.vue'
import SubirPage from '@/views/SubirPage.vue'
import RegisterPage from '@/views/RegisterPage.vue'

const routes: Array<RouteRecordRaw> = [
  { path: '/', redirect: '/home' },
  { path: '/home', name: 'Home', component: HomePage },
  { path: '/login', name: 'Login', component: LoginPage },
  { path: '/perfil', name: 'Perfil', component: PerfilPage },
  { path: '/subir', name: 'Subir', component: SubirPage },
  { path: '/registro', name: 'Registro', component: RegisterPage },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

export default router
