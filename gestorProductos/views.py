from django.shortcuts import get_object_or_404, redirect, render
from gestorProductos.models import Producto, Categoria
from gestorProductos.form import ProductoRegistroForm, CategoriaRegistroForm
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.models import User

# Create your views here.
def productos_list(request):
    if request.user.is_superuser:
        productos = Producto.objects.all()
    else:
        productos = Producto.objects.filter(usuario=request.user)
    return render(request, 'productos.html', {'productos': productos})



def productosData(request):
    productos = Producto.objects.all()
    data = {'productos': productos}
    return render(request, 'productos.html', data)

def productoRegistro(request):
    if request.method == 'POST':
        form = ProductoRegistroForm(request.POST)
        if form.is_valid():
            producto = form.save(commit=False)
            producto.usuario = request.user
            producto.save()
            return HttpResponseRedirect(reverse('productos'))
    else:
        form = ProductoRegistroForm()

    data = {'form': form}  
    return render(request, 'registration/ingresar_producto.html', data)

def eliminarProducto(request,id):
    producto = Producto.objects.get(id=id)
    producto.delete()
    return HttpResponseRedirect(reverse('DataProductos'))

def editarProducto(request, id):
    producto = Producto.objects.get(id=id)
    form = ProductoRegistroForm(instance=producto)

    if request.method == 'POST':
        form = ProductoRegistroForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('productos'))

    data = {'form':form}  
    return render(request, 'registration/ingresar_producto.html', data)


def categorias_list(request):
    categorias = Categoria.objects.all()
    return render(request, 'categorias.html', {'categorias': categorias})

def CategoriaData(request):
    Categorias = Categoria.objects.all()
    data = {'categoria': Categoria}
    return render(request, 'categorias.html', data)

def categoriaRegistro(request):
    if request.method == 'POST':
        form = CategoriaRegistroForm(request.POST)
        if form.is_valid():
            form.save()  # Guarda la nueva categoría
            # Redirige a la vista de lista de categorías
            return redirect('categorias')  # 'categorias' es el nombre de la URL de visualización de categorías
    else:
        form = CategoriaRegistroForm()

    return render(request, 'registration/ingresar_categoria.html', {'form': form})
def eliminarCategoria(request,id):
    categoria = get_object_or_404(Categoria, id=id)
    categoria.delete()
    return redirect('categorias')

def editarCategoria(request, id):
    categoria = Categoria.objects.get(id=id)
    form = CategoriaRegistroForm(instance=categoria)

    if request.method == 'POST':
        form = CategoriaRegistroForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('categorias'))

    data = {'form':form} 
    return render(request, 'registration/ingresar_categoria.html', data)



