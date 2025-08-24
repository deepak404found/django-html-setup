from django.http import HttpResponse


def homeA(request):
    return HttpResponse("Welcome to my project home page!")
