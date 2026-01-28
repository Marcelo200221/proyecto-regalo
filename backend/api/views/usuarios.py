from django.contrib.auth.models import User
from api.serializers import UsuarioSimpleSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated


@api_view(["GET"])
def lista_usuarios(request):
    usuarios = User.objects.all()
    serializer = UsuarioSimpleSerializer(usuarios, many=True)

    return Response(serializer.data)

