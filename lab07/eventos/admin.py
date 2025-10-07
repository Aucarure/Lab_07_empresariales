from django.contrib import admin
from .models import Usuario, Evento, RegistroEvento

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'telefono')

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'lugar', 'fecha_inicio', 'fecha_fin', 'capacidad', 'organizador')
    list_filter = ('fecha_inicio', 'organizador')
    search_fields = ('titulo',)

@admin.register(RegistroEvento)
class RegistroEventoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'evento', 'fecha_registro')
    list_filter = ('fecha_registro',)
