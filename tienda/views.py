from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Producto, Categoria, Pedido, DetallePedido
from .forms import ProductoForm, AgregarCarritoForm


# ============================================
# AUTENTICACIÓN
# ============================================

def registro(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
            return render(request, 'registro.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'El nombre de usuario ya está en uso.')
            return render(request, 'registro.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'El correo ya está registrado.')
            return render(request, 'registro.html')

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        messages.success(request, f'¡Bienvenido {username}!')
        return redirect('catalogo')

    return render(request, 'registro.html')

# ============================================
# Función para verificar si es administrador
# ============================================

def es_admin(user):
    return user.is_staff

# ============================================
# PANEL DE ADMINISTRACIÓN (solo admin)
# ============================================

@login_required
@user_passes_test(es_admin, login_url='catalogo')
def admin_productos(request):
    productos = Producto.objects.all().select_related('categoria')
    return render(request, 'admin_productos.html', {'productos': productos})

@login_required
@user_passes_test(es_admin, login_url='catalogo')
def admin_producto_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Producto creado correctamente.')
            return redirect('admin_productos')
        else:
            messages.error(request, '❌ Revisa los campos.')
    else:
        form = ProductoForm()

    return render(request, 'producto_form.html', {
        'form': form,
        'titulo': 'Crear producto',
        'boton': 'Guardar producto',
    })

@login_required
@user_passes_test(es_admin, login_url='catalogo')
def admin_producto_edit(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ Producto "{producto.nombre}" actualizado.')
            return redirect('admin_productos')
        else:
            messages.error(request, '❌ Revisa los campos.')
    else:
        form = ProductoForm(instance=producto)

    return render(request, 'producto_form.html', {
        'form': form,
        'titulo': 'Editar producto',
        'boton': 'Actualizar producto',
    })

@login_required
@user_passes_test(es_admin, login_url='catalogo')
def admin_producto_delete(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f'✅ Producto "{nombre}" eliminado.')
        return redirect('admin_productos')

    return render(request, 'producto_confirm_delete.html', {'producto': producto})

# ============================================
# AUTENTICACIÓN (continuación)
# ============================================

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'catalogo')
            return redirect(next_url)
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'Sesión cerrada correctamente.')
    return redirect('login')

# ============================================
# CATÁLOGO
# ============================================

def catalogo(request):
    query = request.GET.get('q')
    categoria_id = request.GET.get('categoria')

    productos = Producto.objects.filter(disponible=True).select_related('categoria')

    if query:
        productos = productos.filter(
            Q(nombre__icontains=query) | Q(descripcion__icontains=query)
        )

    if categoria_id and categoria_id.isdigit():
        productos = productos.filter(categoria_id=int(categoria_id))

    paginator = Paginator(productos, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categorias = Categoria.objects.all()

    context = {
        'productos': page_obj,
        'categorias': categorias,
        'query': query,
        'categoria_id': categoria_id,
    }
    return render(request, 'catalogo.html', context)


def detalle_producto(request, id):
    producto = get_object_or_404(Producto, id=id, disponible=True)
    form = AgregarCarritoForm()
    return render(request, 'detalle_producto.html', {'producto': producto, 'form': form})

# ============================================
# CARRITO
# ============================================

def carrito(request):
    carrito = request.session.get('carrito', {})
    items = []
    total = 0

    for producto_id, data in carrito.items():
        producto = Producto.objects.get(id=int(producto_id))
        subtotal = producto.precio * data['cantidad']
        items.append({
            'producto': producto,
            'cantidad': data['cantidad'],
            'subtotal': subtotal,
        })
        total += subtotal

    return render(request, 'carrito.html', {'items': items, 'total': total})


def agregar_al_carrito(request, id):
    producto = get_object_or_404(Producto, id=id, disponible=True)

    if request.method == 'POST':
        form = AgregarCarritoForm(request.POST)
        if form.is_valid():
            cantidad = form.cleaned_data['cantidad']

            carrito = request.session.get('carrito', {})
            producto_id = str(producto.id)

            if producto_id in carrito:
                carrito[producto_id]['cantidad'] += cantidad
            else:
                carrito[producto_id] = {
                    'cantidad': cantidad,
                }

            request.session['carrito'] = carrito
            messages.success(request, f'✅ {cantidad} x "{producto.nombre}" agregado al carrito.')
        else:
            messages.error(request, 'Cantidad inválida.')
    else:
        messages.error(request, 'Método no permitido.')

    return redirect('carrito')


def actualizar_carrito(request, id):
    if request.method == 'POST':
        cantidad = int(request.POST.get('cantidad', 0))
        carrito = request.session.get('carrito', {})
        producto_id = str(id)

        if producto_id in carrito:
            if cantidad > 0:
                carrito[producto_id]['cantidad'] = cantidad
                messages.success(request, 'Carrito actualizado.')
            else:
                del carrito[producto_id]
                messages.info(request, 'Producto eliminado del carrito.')

        request.session['carrito'] = carrito

    return redirect('carrito')


def eliminar_del_carrito(request, id):
    carrito = request.session.get('carrito', {})
    producto_id = str(id)

    if producto_id in carrito:
        del carrito[producto_id]
        request.session['carrito'] = carrito
        messages.info(request, 'Producto eliminado del carrito.')

    return redirect('carrito')


def vaciar_carrito(request):
    request.session['carrito'] = {}
    messages.info(request, 'Carrito vaciado.')
    return redirect('carrito')

# ============================================
# FLUJO DE COMPRA
# ============================================

@login_required
def confirmar_compra(request):
    carrito = request.session.get('carrito', {})
    if not carrito:
        messages.warning(request, 'El carrito está vacío.')
        return redirect('carrito')

    if request.method == 'POST':
        direccion = request.POST.get('direccion_envio')

        if not direccion:
            messages.error(request, 'La dirección de envío es obligatoria.')
            return redirect('confirmar_compra')

        # Crear pedido
        pedido = Pedido.objects.create(
            usuario=request.user,
            total=0,
            estado='pagado',
            direccion_envio=direccion,
        )

        total = 0
        for producto_id, data in carrito.items():
            producto = Producto.objects.get(id=int(producto_id))
            subtotal = producto.precio * data['cantidad']
            DetallePedido.objects.create(
                pedido=pedido,
                producto=producto,
                cantidad=data['cantidad'],
                precio_unitario=producto.precio,
                subtotal=subtotal,
            )
            total += subtotal

        pedido.total = total
        pedido.save()

        # Limpiar carrito
        request.session['carrito'] = {}
        messages.success(request, f'✅ ¡Compra realizada! Pedido #{pedido.id}')

        return redirect('catalogo')

    # Calcular total para mostrar
    items = []
    total = 0
    for producto_id, data in carrito.items():
        producto = Producto.objects.get(id=int(producto_id))
        subtotal = producto.precio * data['cantidad']
        items.append({
            'producto': producto,
            'cantidad': data['cantidad'],
            'subtotal': subtotal,
        })
        total += subtotal

    return render(request, 'confirmar_compra.html', {'items': items, 'total': total})


# ============================================
# PERFIL DE USUARIO
# ============================================

@login_required
def perfil(request):
    pedidos = Pedido.objects.filter(usuario=request.user).order_by('-fecha_creacion')
    return render(request, 'perfil.html', {'pedidos': pedidos})