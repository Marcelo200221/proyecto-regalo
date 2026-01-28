<template>
  <ion-page>
    <ion-header translucent>
      <ion-toolbar>
        <ion-title>Inicio</ion-title>
      </ion-toolbar>
    </ion-header>

    <ion-content fullscreen>
      <div class="hero-wrapper">
        <div class="hero-card">
          <h1>Bienvenido</h1>
          <p>Inicia sesión para ver tu regalo</p>
          <ion-button expand="block" size="large" router-link="/login" router-direction="forward">
            Ir a iniciar sesión
          </ion-button>
        </div>
      </div>
    </ion-content>
  </ion-page>
</template>

<script setup lang="ts">
import { IonButton, IonContent, IonHeader, IonPage, IonTitle, IonToolbar } from '@ionic/vue'
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

onMounted(() => {
  const storedUser = localStorage.getItem('user')
  const token = localStorage.getItem('access_token')
  if (storedUser && token) {
    router.replace({ name: 'Perfil' })
  }
})
</script>

<style scoped>
ion-content {
  --background: #f9fafb;
  color: #000;
}

.hero-wrapper {
  min-height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}

.hero-card {
  width: 100%;
  max-width: 380px;
  text-align: center;
  background: #fff;
  padding: 28px 24px;
  border-radius: 14px;
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.08);
  border: 1px solid #e3e7ed;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.hero-card h1 {
  margin: 0;
  font-size: 22px;
  font-weight: 700;
  color: #000;
}

.hero-card p {
  margin: 0;
  color: #4b5563;
}
</style>
