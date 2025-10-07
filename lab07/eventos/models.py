from django.db import models
from django.utils import timezone

class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.email})"

class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    lugar = models.CharField(max_length=200, blank=True)
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField()
    capacidad = models.PositiveIntegerField(default=0)  
    organizador = models.ForeignKey(Usuario, related_name="eventos_organizados", on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo

    @property
    def inscritos_count(self):
        return self.registros.count()

class RegistroEvento(models.Model):
    usuario = models.ForeignKey(Usuario, related_name="registros", on_delete=models.CASCADE)
    evento = models.ForeignKey(Evento, related_name="registros", on_delete=models.CASCADE)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("usuario", "evento")  

    def __str__(self):
        return f"{self.usuario.nombre} -> {self.evento.titulo}"
