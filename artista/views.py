from django.shortcuts import render

def inicio_artista(request):
    return render(request, 'arte.html')