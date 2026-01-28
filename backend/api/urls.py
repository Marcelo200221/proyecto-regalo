from django.urls import path
from api.views import archivo, usuarios

urlpatterns = [
    path("subir/archivo", archivo.subir_archivo, name="subir-archivo"),
    path("listar/usuarios", usuarios.lista_usuarios, name="listar-usurios"),
    path("llamar/archivos", archivo.llamar_archivos, name="llamar-archivos")
] 
