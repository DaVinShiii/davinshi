from django.db import models
from django.apps import apps
from django.contrib.auth.models import User


class Categoria(models.Model):
    nombre = models.CharField(max_length=50)
    def __str__(self): return self.nombre

class Producto(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="productos")
    nombre = models.CharField(max_length=50)
    descripcion = models.CharField(max_length=50)
    precio = models.PositiveIntegerField()  
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE, 
        null=True,  
        blank=True,  
        related_name="productos" 
    )

    def _str_(self):
        return f"{self.nombre} - {self.categoria.nombre if self.categoria else 'Sin categoría'}"

def agregar_categorias_por_defecto(sender, **kwargs):
    Categoria = apps.get_model('gestorProductos', 'Categoria')
    categorias_por_defecto = ['Alimentos', 'Medicamentos', 'Accesorios','Deporte','Procedimientos']
    for nombre_categoria in categorias_por_defecto:
        Categoria.objects.get_or_create(nombre=nombre_categoria)

