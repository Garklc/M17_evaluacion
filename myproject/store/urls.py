from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('productos/', views.producto_list, name='producto_list'),
    path('productos/crear/', views.producto_create, name='producto_create'),
    path('productos/<int:pk>/', views.producto_detail, name='producto_detail'),
    path('productos/<int:pk>/editar/', views.producto_edit, name='producto_edit'),
    path('productos/<int:pk>/eliminar/', views.producto_delete, name='producto_delete'),
    path('categorias/', views.categoria_list, name='categoria_list'),
    path('categorias/crear/', views.categoria_create_edit, name='categoria_create'),
    path('categorias/<int:pk>/editar/', views.categoria_create_edit, name='categoria_edit'),
    path('etiquetas/', views.etiqueta_list, name='etiqueta_list'),
    path('etiquetas/crear/', views.etiqueta_create_edit, name='etiqueta_create'),
    path('etiquetas/<int:pk>/editar/', views.etiqueta_create_edit, name='etiqueta_edit'),
]

