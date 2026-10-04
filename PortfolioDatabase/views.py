from django.shortcuts import render
from .models import Hobby
from .models import Portfolio
from django.http import HttpResponse


# Create your views here.

#Create home view
def home(request):
   return render(request, 'PortfolioDatabase/home.html')


#Create Hobbies view
def hobbies(request):
    item_list = Hobby.objects.all()
    context = {
        'item_list': item_list,
    }

    return render(request, 'PortfolioDatabase/hobbies.html', context)


#Create Portfolio view
def portfolio(request):
    item_list = Portfolio.objects.all()
    context = {
        'item_list': item_list
    }

    return render(request, 'PortfolioDatabase/portfolio.html', context)


#Create Contact view
def contact(request):
    return render(request, 'PortfolioDatabase/contact.html')



def hobbies_detail(request, item_id):
    item = Hobby.objects.get(pk=item_id)
    context = {
        'item': item
    }
    return render(request, 'PortfolioDatabase/hobbies_detail.html', context)


def portfolio_detail(request, item_id):
    item = Portfolio.objects.get(pk=item_id)
    context = {
            'item': item
        }
    return render(request, 'PortfolioDatabase/portfolio_detail.html', context)