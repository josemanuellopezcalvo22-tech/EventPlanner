from django.shortcuts import render
from django.http import HttpResponse

def inicio(request):
    return render(request, 'planner/index.html')

def graduacion(request):
    return render(request, 'planner/graduacion.html')

def cumpleanos(request):
    return render(request, 'planner/cumpleanos.html')

def boda(request):
    return render(request, 'planner/boda.html')

def bautizo(request):
    return render(request, 'planner/bautizo.html')

def babyshower(request):
    return render(request, 'planner/babyshower.html')

def aniversario(request):
    return render(request, 'planner/aniversario.html')

# 🔥 ESTA ES LA CLAVE
def agregar_carrito(request, nombre, precio):
    return HttpResponse(f"Producto agregado: {nombre} - ${precio}")