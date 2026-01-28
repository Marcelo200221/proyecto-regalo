<template>
  <ion-page>
    <ion-header translucent>
      <ion-toolbar>
        <ion-title>Perfil</ion-title>
      </ion-toolbar>
    </ion-header>

    <ion-content fullscreen>
      <div class="profile-wrapper">
        <div class="profile-card">
          <div class="avatar">{{ initials }}</div>
          <h1>Hola, {{ username }}!</h1>
          <div v-for="archivo in regalo" :key="archivo.id" class="file-card">
            <transition name="fade" mode="out-in">
              <button
                v-if="!estaRevelado(archivo.id)"
                class="reveal-button"
                type="button"
                @click="revelar(archivo.id)"
              >
                <ion-icon :icon="giftOutline" class="gift-icon" />
                <span class="reveal-text">toca aquí para revelar tu regalo</span>
              </button>
              <div v-else class="file-preview">
                <template v-if="esImagen(archivo.archivo)">
                  <ion-img
                    :src="buildFileUrl(archivo.archivo)"
                    alt="archivo subido"
                    class="file-image"
                  ></ion-img>
                </template>

                <template v-else-if="esPdf(archivo.archivo)">
                  <iframe
                    :src="buildFileUrl(archivo.archivo)"
                    class="file-pdf"
                  ></iframe>
                </template>

                <template v-else>
                  <ion-button
                    :href="buildFileUrl(archivo.archivo)"
                    target="_blank"
                  >
                    Ver/descargar
                  </ion-button>
                </template>
              </div>
            </transition>
          </div>
          <p v-if="!regalo">Aquí podrás ver tu regalo una vez se haya subido</p>
          <ion-button @click="logout" router-link="/home" router-direction="forward">Cerrar sesión</ion-button>
        </div>
      </div>
    </ion-content>
  </ion-page>
</template>

<script setup lang="ts">
import { IonContent, IonHeader, IonPage, IonTitle, IonToolbar, IonButton, IonImg, IonIcon } from '@ionic/vue'
import { giftOutline } from 'ionicons/icons'
import { computed, ref } from 'vue'
import api from '@/services/api'
const storedUser = localStorage.getItem('user')
const userActive = storedUser ? JSON.parse(storedUser) : null

interface Archivo {id: number; nombre:string; archivo:string;}

const regalo = ref<Archivo[]>([])
const revelados = ref<Record<number, boolean>>({})

const username = computed(() => userActive?.username || 'Usuario')
const initials = computed(() => (username.value?.[0] || 'U').toUpperCase())

const apiBase = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api'
const mediaBase = apiBase.replace(/\/api\/?$/, '')

const buildFileUrl = (path: string) => {
  if (!path) return ''
  if (/^https?:\/\//i.test(path)) return path
  return `${mediaBase}${path.startsWith('/') ? '' : '/'}${path}`
}

const esImagen = (url: string) => /\.(png|jpe?g)$/i.test(url)
const esPdf = (url: string) => /\.pdf$/i.test(url)

const estaRevelado = (id: number) => Boolean(revelados.value[id])
const revelar = (id: number) => {
  revelados.value = { ...revelados.value, [id]: true }
}

const logout = async () => {
    try{
        if(storedUser){
            localStorage.removeItem("access_token")
            localStorage.removeItem("user")
            console.log("Cerrando sesion")
            return true;
        }
        return "Problema al cerrar sesi?n"
    } catch(error){
        console.error(error)
    }
}

const llamarArchivo = async () => {
  try{
    if(storedUser){
      const res = await api.get("llamar/archivos")
      regalo.value = res.data
    }
  } catch(error){
    console.error("Error al llamar los archivos", error)
  }
}

llamarArchivo()
</script>

<style scoped>

ion-content {
  --background: #f9fafb;
  color: #000;
}

.profile-wrapper {
  min-height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}

.profile-card {
  width: 100%;
  max-width: 380px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  text-align: center;
  background: #fff;
  padding: 28px 24px;
  border-radius: 14px;
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.08);
  border: 1px solid #e3e7ed;
}

.profile-card h1 {
  margin: 0;
  font-size: 22px;
  font-weight: 700;
  color: #000;
}

.profile-card p {
  margin: 0;
  color: #4b5563;
}

.avatar {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background: linear-gradient(135deg, #0f172a, #1e293b);
  color: #fff;
  display: grid;
  place-items: center;
  font-size: 28px;
  font-weight: 700;
  margin: 0 auto 8px;
}

.file-card {
  width: 100%;
  display: flex;
  justify-content: center;
}

.reveal-button {
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  padding: 18px 14px;
  border-radius: 12px;
  border: 2px dashed #fbbf24;
  background: #fff7ed;
  color: #1f2937;
  cursor: pointer;
}

.reveal-button:focus-visible {
  outline: 3px solid #f59e0b;
  outline-offset: 2px;
}

.gift-icon {
  font-size: 56px;
  color: #f59e0b;
  animation: gift-bounce 1.1s infinite;
}

.reveal-text {
  font-size: 14px;
  font-weight: 600;
  color: #92400e;
}

.file-preview {
  width: 100%;
}

ion-img.file-image {
  width: 100%;
  border-radius: 12px;
  overflow: hidden;
}

.file-pdf {
  width: 100%;
  height: 400px;
  border-radius: 12px;
  border: 1px solid #e2e8f0;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 300ms ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

@keyframes gift-bounce {
  0%,
  100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-6px);
  }
}
</style>
