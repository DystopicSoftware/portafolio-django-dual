from django.shortcuts import render

def inicio_tech(request):
    return render(request, 'tech.html')