from django.http import HttpResponse
from django.shortcuts import render


def homepage(requesting):
    # return HttpResponse("./homepage.html")
    return render(requesting, "homepage.html")