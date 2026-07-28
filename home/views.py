from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Viraj! Welcome to Django 🚀")