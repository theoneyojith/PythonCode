'''
from django.shortcuts import render
from django.http import HttpResponse                #This is just to print a simple statement view

# Create your views here.
def members(request):
    return HttpResponse("Hello bro.")
'''
'''
from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

def members(request):
    template = loader.get_template('myfirst.html')      #Importing the template folder and using that html file we created there
    return HttpResponse(template.render())
'''
from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render
from .models import Member

def members(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('all_members.html')
    context = {
        'mymembers': mymembers,
    }
    return HttpResponse(template.render(context, request))

# to deal with details view
def details(request, id):
    mymember = Member.objects.get(id=id)
    template = loader.get_template('details.html')
    context = {
        'mymembers': mymember,
    }
    return HttpResponse(template.render(context, request))