from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Usuario, Evento, RegistroEvento
from .forms import UsuarioForm, EventoForm, RegistroEventoForm

def index(request):
    eventos = Evento.objects.all().order_by('fecha_inicio')
    return render(request, 'eventos/index.html', {'eventos': eventos})

def evento_detalle(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    registros = RegistroEvento.objects.filter(evento=evento)
    return render(request, 'eventos/evento_detalle.html', {'evento': evento, 'registros': registros})

def evento_nuevo(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento creado correctamente.')
            return redirect('index')
    else:
        form = EventoForm()
    return render(request, 'eventos/evento_form.html', {'form': form, 'accion': 'Crear evento'})

def evento_editar(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento actualizado correctamente.')
            return redirect('evento_detalle', pk=evento.pk)
    else:
        form = EventoForm(instance=evento)
    return render(request, 'eventos/evento_form.html', {'form': form, 'accion': 'Editar evento'})

def evento_eliminar(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        evento.delete()
        messages.success(request, 'Evento eliminado.')
        return redirect('index')
    return render(request, 'eventos/evento_eliminar.html', {'evento': evento})

def usuario_nuevo(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuario registrado correctamente.')
            return redirect('index')
    else:
        form = UsuarioForm()
    return render(request, 'eventos/usuario_form.html', {'form': form})

def registrar_en_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        form = RegistroEventoForm(request.POST)
        if form.is_valid():
            registro = form.save(commit=False)
            registro.evento = evento
            registro.save()
            messages.success(request, 'Usuario registrado al evento.')
            return redirect('evento_detalle', pk=evento.pk)
    else:
        form = RegistroEventoForm(initial={'evento': evento})
    return render(request, 'eventos/registro_form.html', {'form': form, 'evento': evento})
