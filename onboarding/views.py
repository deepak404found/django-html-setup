from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def login(req):
    # return HttpResponse("Login Page 12345")
    return render(req, "login.html")
