from . import views
from django.urls import path

app_name = 'PortfolioDatabase'
urlpatterns = [
    path('', views.home, name="home"),

    path('hobbies/', views.hobbies, name="hobbies"),
    path('hobbies/<int:item_id>/', views.hobbies_detail, name="hobbies_detail"),

    path('portfolio/', views.portfolio, name="portfolio"),
    path('portfolio/<int:item_id>/', views.portfolio_detail, name="portfolio_detail"),
    
    path('contact/', views.contact, name="contact"),

     # Add a new portfolio 
    path('add/', views.create_portfolio, name="create_portfolio"),

    path('portfolio/<int:item_id>/edit/', views.edit_portfolio, name="edit_portfolio"),

    path('portfolio/<int:item_id>/delete/', views.delete_portfolio, name="delete_portfolio"),
]
