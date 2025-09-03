from django.db import models
# Create your models here.
class Membresia(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    identificacion = models.PositiveIntegerField()
    telefono = models.PositiveIntegerField()
    fotoUsuario = models.ImageField(upload_to='uploads/empleados', null=True, blank=True)
    def __str__(self):
        return f"{self.nombre} {self.apellido} {self.identificacion} {self.telefono} {self.fotoUsuario}"