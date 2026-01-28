from rest_framework import serializers
from api.models import Archivo
from django.contrib.auth.models import User
from dj_rest_auth.registration.serializers import RegisterSerializer
from rest_framework_simplejwt.tokens import RefreshToken
import os
import mimetypes


class UsuarioSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "first_name", "last_name","username"]

class CustomRegistrationSerializer(RegisterSerializer):
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Este email ya esta registrado")
        return value

    def get_cleaned_data(self):
        data = super().get_cleaned_data()
        data["first_name"] = self.validated_data.get("first_name", "")
        data["last_name"] = self.validated_data.get("last_name", "")
        return data

    def save(self, request):
        user = super().save(request)
        user.first_name = self.cleaned_data.get("first_name", "")
        user.last_name = self.cleaned_data.get("last_name", "")
        user.save()
        return user

class JWTSerializer(serializers.Serializer):
    user = serializers.SerializerMethodField()
    token = serializers.SerializerMethodField()

    def get_user(self, obj):
        user = obj.get("user")
        return {
            "id": user.id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "username": user.username,
        }

    def get_token(self, obj):
        user = obj.get("user")
        refresh = RefreshToken.for_user(user)
        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token)
        }
    

class ArchivoSerializer(serializers.ModelSerializer):
    archivo = serializers.FileField(write_only=False)
    usuario = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Archivo
        fields = ["id", "nombre", "archivo", "usuario"]

    def validate_archivo(self, value):
        max_mb = 200
        if value.size > max_mb * 1024 * 1024:
            raise serializers.ValidationError(f"El archivo supera {max_mb} MB")

        ext = os.path.splitext(value.name)[1].lower()
        extensiones_permitidas = {".pdf", ".png", ".jpg", ".jpeg"}
        if ext not in extensiones_permitidas:
            raise serializers.ValidationError("Formato no permitido")

        # MIME: usa content_type si viene, si no, intenta adivinar
        mime = getattr(value, "content_type", None) or mimetypes.guess_type(value.name)[0]
        mime_permitidos = {"application/pdf", "image/png", "image/jpeg"}
        if mime and mime not in mime_permitidos:
            raise serializers.ValidationError("Tipo de archivo no permitido")

        return value
    

