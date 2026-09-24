from django.shortcuts import render
from .models import Hobby
from .models import Portfolio
from django.http import HttpResponse


# Create your views here.

#Create home view
def home(request):
    welcome = '<h1>WELCOME!</h1>'
    welcome += "<h2>Hi, I'm Komlan.</h2>"
    welcome += '<p>I am a Computer Science student interested in technology, programming, and IT.</p>'
    welcome += '<p>Welcome to my portfolio website!</p>'
    welcome += '<a href="/PortfolioDatabase/hobbies/">Hobbies</a> | <a href="/PortfolioDatabase/portfolio/">Portfolio</a> | <a href="/PortfolioDatabase/contact/">Contact</a>'
    return HttpResponse(welcome)


#Create Hobbies view
def hobbies(request):
    item_list = Hobby.objects.all()

    output = '<h1>HOBBIES</h1><hr>'
    for hobby in item_list:
        output += '<h3>' + hobby.name + '</h3>'
        output += '<p>' + hobby.description + '</p>'

    output += '<a href="/PortfolioDatabase/">Back to Home</a>'
    return HttpResponse(output)


#Create Portfolio view
def portfolio(request):
    item_list = Portfolio.objects.all()

    output = '<h1>MY PORTFOLIO</h1><hr>'
    for project in item_list:
        output += '<h3>' + project.name + '</h3>'
        output += '<p>' + project.description + '</p>'

    output += '<a href="/PortfolioDatabase/">Back to Home</a>'
    return HttpResponse(output)


#Create Contact view
def contact(request):
    output = '<h1>CONTACT</h1><hr>'
    output += '<p><strong>Student Email:</strong></p>'
    output += '<p>komlanassogba@mail.weber.edu</p>'
    output += '<a href="/PortfolioDatabase/">Back to Home</a>'
    return HttpResponse(output)