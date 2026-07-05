from django.contrib import admin
from .models import Genre, Movie, UserProfile

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'release_year', 'imdb_rating', 'genre']
    list_filter = ['genre', 'release_year']
    search_fields = ['title', 'description']
    list_editable = ['imdb_rating']

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user']
    filter_horizontal = ['favorite_genres']