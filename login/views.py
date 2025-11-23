from django.http import HttpResponse

def home(request):
    return HttpResponse("home ishlayapti!")

def register(request):
    return HttpResponse("Register ishlayapti!")
