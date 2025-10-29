from django.urls import path
from . import views

app_name = 'app_destinos'

urlpatterns = [
    path('', views.listar_destinos, name='listar_destinos'),
    path('crear/', views.crear_destino, name='crear_destino'),
    path('destino/<int:destino_id>/', views.detalle_destino, name='detalle_destino'),
    path('destino/<int:destino_id>/editar/', views.editar_destino, name='editar_destino'),
    path('destino/<int:destino_id>/borrar/', views.borrar_destino, name='borrar_destino'),
]