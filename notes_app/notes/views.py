from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def congrats(request):
    return HttpResponse("Hello from Notes app.")