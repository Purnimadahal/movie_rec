from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Movie, Genre, UserProfile, Industry
from .forms import SignUpForm, IndustrySelectionForm, GenreSelectionForm
import requests

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('industry_selection')
    else:
        form = SignUpForm()
    return render(request, 'movieapp/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('industry_selection')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'movieapp/login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def industry_selection(request):
    if request.method == 'POST':
        print("="*50)
        print("POST request received")
        print("POST data:", request.POST)
        
        form = IndustrySelectionForm(request.POST)
        if form.is_valid():
            print("Form is valid!")
            industry = form.cleaned_data['industry']
            print(f"Selected industry: {industry}")
            
            profile, created = UserProfile.objects.get_or_create(user=request.user)
            profile.preferred_industry = industry
            profile.save()
            print(f"Saved to profile. Redirecting to genre_selection")
            return redirect('genre_selection')
        else:
            print("Form is invalid!")
            print("Form errors:", form.errors)
    else:
        form = IndustrySelectionForm()
    
    return render(request, 'movieapp/industry_selection.html', {'form': form})

@login_required
def genre_selection(request):
    if request.method == 'POST':
        form = GenreSelectionForm(request.POST)
        if form.is_valid():
            genre = form.cleaned_data['genre']
            return redirect('movie_list', genre_id=genre.id)
    else:
        form = GenreSelectionForm()
    
    return render(request, 'movieapp/genre_selection.html', {'form': form})

@login_required
def movie_list(request, genre_id):
    # Get user's preferred industry
    try:
        preferred_industry = request.user.userprofile.preferred_industry
    except:
        preferred_industry = None
    
    # Get movies for selected genre, filtered by industry if preferred
    genre = get_object_or_404(Genre, id=genre_id)
    
    if preferred_industry:
        movies = Movie.objects.filter(genre=genre, industry=preferred_industry).order_by('-imdb_rating')
        # If no movies in preferred industry, show all movies in that genre
        if not movies.exists():
            movies = Movie.objects.filter(genre=genre).order_by('-imdb_rating')
            messages.info(request, f"No {preferred_industry.name} movies found in this genre. Showing all movies.")
    else:
        movies = Movie.objects.filter(genre=genre).order_by('-imdb_rating')
    
    return render(request, 'movieapp/movie_list.html', {
        'movies': movies,
        'genre': genre,
        'preferred_industry': preferred_industry
    })

@login_required
def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    
    # Get similar movies (same genre, same industry if possible)
    similar_movies = Movie.objects.filter(
        genre=movie.genre
    ).exclude(
        id=movie.id
    )
    
    # Try to get same industry movies first
    same_industry_movies = similar_movies.filter(industry=movie.industry).order_by('-imdb_rating')[:5]
    if same_industry_movies.exists():
        similar_movies = same_industry_movies
    else:
        similar_movies = similar_movies.order_by('-imdb_rating')[:5]
    
    return render(request, 'movieapp/movie_detail.html', {
        'movie': movie,
        'similar_movies': similar_movies
    })

@login_required
def search_movies(request):
    query = request.GET.get('q', '')
    if query:
        movies = Movie.objects.filter(title__icontains=query).order_by('-imdb_rating')
    else:
        movies = []
    
    return render(request, 'movieapp/search_results.html', {
        'movies': movies,
        'query': query
    })

def home_redirect(request):
    if request.user.is_authenticated:
        return redirect('industry_selection')
    return redirect('login')

@login_required
def watch_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    
    # Format movie name for URL
    movie_name = movie.title.replace(' ', '-').lower()
    
    # Single reliable streaming source
    embed_url = f"https://vidsrc.xyz/embed/movie/{movie_name}"
    
    return render(request, 'movieapp/watch.html', {
        'movie': movie,
        'embed_url': embed_url
    })