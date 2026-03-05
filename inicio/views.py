from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(request):
    return HttpResponse("Hola, bienvenido a mi sitio web de Andres!😶‍🌫️")

def gato(request):
    return HttpResponse("Miau, soy un gato! 🐱")

def perro(request):
    
    return HttpResponse("Guau, soy un perro! 🐶")
