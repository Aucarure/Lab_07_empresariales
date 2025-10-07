from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('evento/<int:pk>/', views.evento_detalle, name='evento_detalle'),
    path('evento/nuevo/', views.evento_nuevo, name='evento_nuevo'),
    path('evento/<int:pk>/editar/', views.evento_editar, name='evento_editar'),
    path('evento/<int:pk>/eliminar/', views.evento_eliminar, name='evento_eliminar'),
    path('usuario/nuevo/', views.usuario_nuevo, name='usuario_nuevo'),
    path('evento/<int:pk>/registrar/', views.registrar_en_evento, name='registrar_en_evento'),
]
