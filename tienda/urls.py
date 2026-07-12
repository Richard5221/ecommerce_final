from django.urls import path
from . import views

urlpatterns = [
    # Autenticación
    path('registro/', views.registro, name='registro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Catálogo
    path('', views.catalogo, name='catalogo'),
    path('producto/<int:id>/', views.detalle_producto, name='detalle_producto'),

    # Carrito
    path('carrito/', views.carrito, name='carrito'),
    path('agregar/<int:id>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('actualizar/<int:id>/', views.actualizar_carrito, name='actualizar_carrito'),
    path('eliminar/<int:id>/', views.eliminar_del_carrito, name='eliminar_del_carrito'),
    path('vaciar-carrito/', views.vaciar_carrito, name='vaciar_carrito'),

    # Compra
    path('confirmar-compra/', views.confirmar_compra, name='confirmar_compra'),

    # Perfil
    path('perfil/', views.perfil, name='perfil'),

    # Admin (solo staff)
    path('admin-productos/', views.admin_productos, name='admin_productos'),
    path('admin-productos/crear/', views.admin_producto_create, name='admin_producto_create'),
    path('admin-productos/editar/<int:id>/', views.admin_producto_edit, name='admin_producto_edit'),
    path('admin-productos/eliminar/<int:id>/', views.admin_producto_delete, name='admin_producto_delete'),
]