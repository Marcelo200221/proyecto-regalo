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
          <h1>Sube los regalos que hayas creado</h1>
          <input type="file" @change="onFileChange">
          <ion-select v-model="usuarioSeleccionado" placeholder="Selecciona un usuario">
            <ion-select-option
              v-for="usuario in usuarios"
              :key="usuario.id"
              :value="usuario.id"
            >
              {{ usuario.username }}
            </ion-select-option>
          </ion-select>
          <ion-button @click="subir_imagen"  router-link="/home" router-direction="forward">Subir regalo</ion-button>
        </div>
      </div>
    </ion-content>
  </ion-page>
</template>

<script setup lang="ts">
import { IonContent, IonHeader, IonPage, IonTitle, IonToolbar, IonButton, IonSelect, IonSelectOption} from '@ionic/vue'
import { onMounted, ref } from 'vue'
import api from "@/services/api"

interface Usuario {
    id: number | string,
    first_name: string,
    last_name: string,
    username: string
}

const usuarios = ref<Usuario[]>([])
const usuarioSeleccionado = ref<Usuario['id'] | null>(null)
const archivoSeleccionado = ref<File | null>(null)

const cargar_usuarios = async () => {
    try{
        const res = await api.get<Usuario[]>("listar/usuarios")
        usuarios.value = res.data
        console.log(usuarios.value)
    } catch(error){
        console.error("Error al cargar")
    }
}

const onFileChange = (event: Event) => {
    const files = (event.target as HTMLInputElement)?.files
    archivoSeleccionado.value = files && files.length ? files[0] : null
}

const subir_imagen = async () => {
    if (!usuarioSeleccionado.value || !archivoSeleccionado.value) {
        console.error("Falta seleccionar usuario o archivo")
        return
    }

    const formData = new FormData()
    formData.append("nombre", String(usuarioSeleccionado.value))
    formData.append("archivo", archivoSeleccionado.value)

    try{
        await api.post("subir/archivo", formData, {
            headers: {
                "Content-Type": "multipart/form-data"
            }
        })
    } catch(error){
        console.error("Error al subir el archivo", error)
    }
}

onMounted(() => {
    cargar_usuarios()
})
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

ion-select{
    color: #000;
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
</style>
