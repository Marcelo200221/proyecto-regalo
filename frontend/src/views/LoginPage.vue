<template>
  <ion-page>
    <ion-header translucent>
      <ion-toolbar>
        <ion-title>Login</ion-title>
      </ion-toolbar>
    </ion-header>

    <ion-content fullscreen>
      <div class="auth-wrapper">
        <div class="auth-card">
          <h1>Inicia Sesion</h1>
          <ion-input
            class="field"
            type="text"
            v-model="username"
            label="Usuario"
            label-placement="stacked"
            placeholder="Ingresa tu usuario"
          ></ion-input>
          <ion-input
            class="field"
            type="password"
            v-model="password"
            label="Contrasena"
            label-placement="stacked"
            placeholder="Ingresa tu contrasena"
          ></ion-input>

          <ion-button :disabled="loading" expand="block" @click="login" router-link="/perfil" router-direction="forward">Iniciar Sesion</ion-button>
        </div>
      </div>
    </ion-content>
  </ion-page>
</template>


<script setup lang="ts">
import { IonContent, IonHeader, IonPage, IonTitle, IonToolbar, IonInput, IonButton } from '@ionic/vue';
import api from "@/services/api"
import { ref } from "vue";

const username = ref("");
const password = ref("");
const loading = ref(false);
const error = ref("");

const login = async () => {
    loading.value = true;
    error.value = "";
    try{
        const res = await api.post("/auth/login/", {
            username: username.value,
            password: password.value,
        });
        const token = res.data?.access || res.data?.token?.access;
        if (token) {
          localStorage.setItem("access_token", token);
        }
        if (res.data?.user) {
          const userJson = typeof res.data.user === "string" ? res.data.user : JSON.stringify(res.data.user);
          localStorage.setItem("user", userJson);
        }
    } catch (err: any){
        error.value = err.response?.data?.detail || "Error al iniciar sesion"
    } finally {
        loading.value = false
    }
};
</script>

<style scoped>

ion-content {
  --background: #f9fafb;
  color: #000;
}

.auth-wrapper {
  min-height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}

.auth-card {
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

.auth-card h1 {
  margin: 0 0 4px;
  font-size: 22px;
  font-weight: 700;
  color: #000;
}

.field {
  --background: #fdfdfd;
  --color: #000;
  --padding-start: 12px;
  --padding-end: 12px;
  --highlight-color-focused: #0f172a;
  border: 1px solid #c5ced8;
  border-radius: 12px;
  height: 50px;
  display: flex;
  align-items: center;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.field:focus-within {
  border-color: #0f172a;
  box-shadow: 0 0 0 3px rgba(15, 23, 42, 0.1);
  background: #fff;
}
</style>
