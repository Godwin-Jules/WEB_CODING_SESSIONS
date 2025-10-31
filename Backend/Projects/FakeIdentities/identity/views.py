from django.http import HttpResponse
from django.shortcuts import render


def homepage(request):
    return render(request, 'identity/index.html')


def all_identities(request):
    return HttpResponse('All identiies\' page also works!')


def single_identity(request, id):
    return HttpResponse(f'This works for id: {id} too!')
