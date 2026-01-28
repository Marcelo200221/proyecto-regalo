from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Archivo(models.Model):
    nombre = models.CharField(max_length=100, blank=False, null=False)
    archivo = models.FileField(upload_to="uploads/",blank=False, null=False)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="archivos")

    def __str__(self):
        return f"Archvo: - {self.archivo}"
