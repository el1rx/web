# pages/urls.py
from django.urls import path
from . import views

app_name = 'pages'

from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('products/', views.product_list, name='product_list'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('hello/', views.hello, name='hello'),
    path('greet/', views.greet, name='greet'),
    path('search/', views.search, name='search'),
    path('feedback/', views.feedback, name='feedback'),
    path('feedback/done/', views.feedback_done, name='feedback_done'),
    path('api/products/', views.api_products, name='api_products'),
    path('api/products/<int:product_id>/', views.api_product, name='api_product'),
    path('subscribe/', views.subscribe, name='subscribe'),
    path('info/', views.request_info, name='request_info'),
    path('square/<int:n>/', views.calculate_square, name='calculate_square'),
    path('movies/', views.movie_list, name='movie_list'),
    path('api/movies/<int:movie_id>/', views.movie_json, name='movie_json'),
    path('films/', views.film_list, name='film_list'),
    path('films/<int:film_id>/', views.film_detail, name='film_detail'),
]
