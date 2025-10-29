from django.shortcuts import render, get_object_or_404, redirect
from .models import Destino, PaquetesTurismo 
from .forms import DestinoForm 

# --- VISTAS PARA DESTINOS (CRUD COMPLETO) ---

def listar_destinos(request):
    """Muestra una lista de todos los destinos de viaje."""
    # Renombrado de 'artistas' a 'destinos'
    destinos = Destino.objects.all() 
    return render(request, 'listar_destinos.html', {'destinos': destinos})

def detalle_destino(request, destino_id):
    """Muestra el detalle de un destino específico y sus paquetes asociados."""
    # Renombrado de 'artista' a 'destino' y búsqueda por ID
    destino = get_object_or_404(Destino, id=destino_id) 
    
    # Paquetes asociados a este destino a través del related_name='paquetes'
    paquetes = destino.paquetes.all() 
    
    return render(request, 'detalle_destino.html', {'destino': destino, 'paquetes': paquetes})

def crear_destino(request):
    """Permite crear un nuevo destino de viaje."""
    if request.method == 'POST':
        form = DestinoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # Redirección corregida con el nombre de la app: 'app_destinos'
            return redirect('app_destinos:listar_destinos') 
    else:
        form = DestinoForm()
        
    return render(request, 'formulario_destino.html', {'form': form, 'titulo': 'Crear Nuevo Destino'}) 

def editar_destino(request, destino_id):
    """Permite editar un destino existente."""
    destino = get_object_or_404(Destino, id=destino_id) 
    
    if request.method == 'POST':
        form = DestinoForm(request.POST, request.FILES, instance=destino) 
        if form.is_valid():
            form.save()
            # Redirección corregida con el nombre de la app: 'app_destinos'
            return redirect('app_destinos:detalle_destino', destino_id=destino.id) 
    else:
        form = DestinoForm(instance=destino)
        
    return render(request, 'formulario_destino.html', {'form': form, 'titulo': 'Editar Destino'})

def borrar_destino(request, destino_id):
    """Permite eliminar un destino (y sus paquetes asociados, por CASCADE)."""
    destino = get_object_or_404(Destino, id=destino_id) 
    
    if request.method == 'POST':
        destino.delete()
        # Redirección corregida con el nombre de la app: 'app_destinos'
        return redirect('app_destinos:listar_destinos') 
        
    return render(request, 'confirmar_borrar.html', {'destino': destino})