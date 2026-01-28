from api.models import Archivo
from api.serializers import ArchivoSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def subir_archivo(request):
    data = {
        "archivo": request.FILES.get("archivo"),
        "nombre": request.data.get("nombre")
    }

    if not request.user.is_authenticated:
        return Response(
            {"error": "Usuario no autenticado"},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    if not data["archivo"]:
        return Response(
            {"error": "No se encuentra el archivo"},
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = ArchivoSerializer(data=data, context={"request": request})

    if serializer.is_valid():
        serializer.save(usuario=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(
        serializer.errors, 
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def llamar_archivos(request):
    if not request.user.is_authenticated:
        return Response(
            {"error": "Usuario no reconocido"},
            status=status.HTTP_404_NOT_FOUND
        )
    
    usuario = request.user

    try:
        archivo = Archivo.objects.filter(usuario = usuario)
        serializer = ArchivoSerializer(archivo, many=True)
        return Response(serializer.data)
    except Archivo.DoesNotExist:
        return Response(
            {"error": "Usuario no tiene archivos subidos"},
            status=status.HTTP_400_BAD_REQUEST
        )
