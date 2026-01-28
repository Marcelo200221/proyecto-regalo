<template>
  <ion-page>
    <ion-header translucent>
      <ion-toolbar>
        <ion-title>Registro</ion-title>
      </ion-toolbar>
    </ion-header>

    <ion-content fullscreen>
      <div class="auth-wrapper">
        <div class="auth-card">
          <h1>Registrar usuarios</h1>
          <ion-input
            class="field"
            type="text"
            v-model="username"
            label="Usuario"
            label-placement="stacked"
            placeholder="Ingresa tu nombre de usuario"
          ></ion-input>
          <ion-input
            class="field"
            type="text"
            v-model="nombre"
            label="Nombre"
            label-placement="stacked"
            placeholder="Ingresa tu nombre"
          ></ion-input>
          <ion-input
            class="field"
            type="text"
            v-model="apellido"
            label="Apellido"
            label-placement="stacked"
            placeholder="Ingresa tu apellido"
          ></ion-input>
          <ion-input
            class="field"
            type="text"
            v-model="correo"
            label="Correo"
            label-placement="stacked"
            placeholder="Ingresa tu correo"
          ></ion-input>
          <ion-input
            class="field"
            type="password"
            v-model="password"
            label="Contrasena"
            label-placement="stacked"
            placeholder="Ingresa tu contrasena"
          ></ion-input>
          <ion-input
            class="field"
            type="password"
            v-model="password2"
            label="Confirmar Contrasena"
            label-placement="stacked"
            placeholder="Ingresa tu contrasena nuevamente"
          ></ion-input>

          <ion-button :disabled="loading" expand="block" @click="register">Registrar</ion-button>
        </div>
      </div>
    </ion-content>
  </ion-page>
</template>


<script setup lang="ts">
import { IonContent, IonHeader, IonPage, IonTitle, IonToolbar, IonInput, IonButton } from '@ionic/vue';
import api from "@/services/api"
import { ref } from "vue";
import { useRouter } from 'vue-router';
import { pauseSharp } from 'ionicons/icons';

const username = ref("");
const password = ref("");
const password2 = ref("");
const nombre = ref("");
const apellido = ref("");
const correo = ref("");
const loading = ref(false);
const error = ref("");
const router = useRouter()

const register = async () => {
    loading.value = true;
    error.value = "";
    if(password2.value != password.value){
        console.log("Las contraseñas no coinciden")
        return false;
    }
    try{
        await api.post("/registration", {
            username: username.value,
            first_name: nombre.value,
            last_name: apellido.value,
            email: correo.value,
            password1: password.value,
            password2: password2.value
        }).then(() => {
            router.push("/login")
        });
        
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
