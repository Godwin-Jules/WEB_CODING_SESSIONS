from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(request):
    return HttpResponse("<h1>Bienvenue sur ma page officielle où on traite tout ce qui concerne le web dans son ensemble par exemple !</h1><p>Let's dance together</p>")