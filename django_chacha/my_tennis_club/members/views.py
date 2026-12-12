'''
from django.shortcuts import render
from django.http import HttpResponse                #This is just to print a simple statement view

# Create your views here.
def members(request):
    return HttpResponse("Hello bro.")
'''
from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

def members(request):
    template = loader.get_template('myfirst.html')      #Importing the template folder and using that html file we created there
    return HttpResponse(template.render())