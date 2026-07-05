import requests
from django.core.management.base import BaseCommand
from movieapp.models import Movie

class Command(BaseCommand):
    help = 'Fetch movie posters from TMDB API'
    
    def handle(self, *args, **kwargs):
        # 🔴 REPLACE WITH YOUR ACTUAL API KEY 🔴
        API_KEY = 'f1a7cb142221998aff6216bca79f4bbc'  # <-- Put your API key here
        BASE_URL = 'https://api.themoviedb.org/3'
        IMAGE_BASE_URL = 'https://image.tmdb.org/t/p/w500'
        
        updated_count = 0
        not_found = []
        
        for movie in Movie.objects.all():
            self.stdout.write(f"Searching for: {movie.title}")
            
            # Search for the movie
            search_url = f"{BASE_URL}/search/movie"
            params = {
                'api_key': API_KEY,
                'query': movie.title,
                'year': movie.release_year
            }
            
            try:
                response = requests.get(search_url, params=params)
                data = response.json()
                
                if data.get('results'):
                    # Get the first result
                    poster_path = data['results'][0].get('poster_path')
                    if poster_path:
                        poster_url = f"{IMAGE_BASE_URL}{poster_path}"
                        movie.poster_url = poster_url
                        movie.save()
                        updated_count += 1
                        self.stdout.write(self.style.SUCCESS(f"  ✅ Updated: {movie.title}"))
                    else:
                        not_found.append(movie.title)
                        self.stdout.write(self.style.WARNING(f"  ⚠️ No poster for: {movie.title}"))
                else:
                    not_found.append(movie.title)
                    self.stdout.write(self.style.WARNING(f"  ⚠️ Not found: {movie.title}"))
                    
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"  ❌ Error: {movie.title} - {str(e)}"))
        
        self.stdout.write(self.style.SUCCESS(f"\n✅ Updated {updated_count} movies with TMDB posters"))
        if not_found:
            self.stdout.write(self.style.WARNING(f"⚠️ No posters found for: {', '.join(not_found)}"))