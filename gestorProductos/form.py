from django import forms
from gestorProductos.models import Producto, Categoria

class CategoriaRegistroForm(forms.ModelForm):
    nombre = forms.CharField()
    nombre.widget.attrs['class'] = 'form-control'

    class Meta:
        model = Categoria
        fields = ['nombre']



class ProductoRegistroForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'categoria', 'usuario']
        exclude = ['usuario']


