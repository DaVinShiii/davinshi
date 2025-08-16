from django.urls import path
from gestorProductos import views
from gestorProductos.views import productosData, productoRegistro, eliminarProducto, editarProducto
from gestorProductos.views import CategoriaData, categoriaRegistro, eliminarCategoria, editarCategoria
from django.urls import path
from . import views
urlpatterns = [
    
path('productosdata/', productosData, name='DataProductos'),
path('productoRegistro/', productoRegistro, name='RegistroProducto'),
path('eliminarProducto/<int:id>/', eliminarProducto, name='EliminarProducto'),
path('editarProducto/<int:id>/', editarProducto, name='EditarProducto'),
path('categoriadata/', CategoriaData, name='DataCategoria'),
path('categoriaRegistro/', categoriaRegistro, name='RegistroCategoria'),
path('eliminarCategoria/<int:id>/', eliminarCategoria, name='EliminarCategoria'),
path('editarCategoria/<int:id>/', editarCategoria, name='EditarCategoria'),
path('categorias/', views.categorias_list, name='categorias'),
path('registro_categoria/', views.categoriaRegistro, name='categoriaRegistro'),
]