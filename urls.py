from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('graduacion/', views.graduacion, name='graduacion'),
    path('cumpleaños/', views.cumpleanos, name='cumpleaños'),
    path('boda/', views.boda, name='boda'),
    path('bautizo/', views.bautizo, name='bautizo'),
    path('babyshower/', views.babyshower, name='babyshower'),
    path('aniversario/', views.aniversario, name='aniversario'),

    # 🔥 IMPORTANTE PARA TODOS LOS EVENTOS
    path('agregar/<str:nombre>/<int:precio>/', views.agregar_carrito, name='agregar_carrito'),
]