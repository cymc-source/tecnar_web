from django.db import models
class Cliente(models.Model):
    nombre=models.CharField(max_length=100)
    apellido=models.CharField(max_length=100)
    correo=models.EmailField(null=True, blank=True)
    telefono=models.CharField(max_length=20, null=True, blank=True)
    direccion=models.CharField(max_length=200, null=True, blank=True)
    ciudad=models.CharField(max_length=100, null=True, blank=True)
    creado=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
