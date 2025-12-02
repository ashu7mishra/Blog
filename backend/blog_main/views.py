# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("<h1 align=center>Welcome to the Blog Home Page!</h1>")

from django.shortcuts import render
def home(request):
    return render(request, 'home.html')