from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ContactForm, PortfolioForm
from .models import Hobby, Portfolio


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
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('PortfolioDatabase:contact')
    else:
        form = ContactForm()    
    return render(request, 'PortfolioDatabase/contact.html', {'form': form})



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



@login_required
def create_portfolio(request):
    form = PortfolioForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('PortfolioDatabase:portfolio')

    return render(request, 'PortfolioDatabase/portfolio-form.html', {'form': form})



@login_required
def edit_portfolio(request, item_id):
    item = get_object_or_404(Portfolio, pk=item_id)
    form = PortfolioForm(request.POST or None, instance=item)

    if form.is_valid():
        form.save()
        return redirect('PortfolioDatabase:portfolio')

    return render(request, 'PortfolioDatabase/portfolio-form.html', {'form': form})




@login_required
def delete_portfolio(request, item_id):
    item = get_object_or_404(Portfolio, pk=item_id)

    if request.method == 'POST':
        item.delete()
        return redirect('PortfolioDatabase:portfolio')

    return render(request, 'PortfolioDatabase/portfolio-delete.html', {'item': item})
