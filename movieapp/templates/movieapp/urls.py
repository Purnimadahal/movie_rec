from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_redirect, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('industry-selection/', views.industry_selection, name='industry_selection'),
    path('genre-selection/', views.genre_selection, name='genre_selection'),
    path('genre/<int:genre_id>/movies/', views.movie_list, name='movie_list'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('watch/<int:movie_id>/', views.watch_movie, name='watch_movie'),  # Add this line
    path('search/', views.search_movies, name='search'),
]