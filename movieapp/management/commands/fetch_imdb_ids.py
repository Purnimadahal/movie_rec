import requests
from django.core.management.base import BaseCommand
from movieapp.models import Movie

class Command(BaseCommand):
    help = 'Fetch IMDb IDs for movies using TMDB API'
    
    def handle(self, *args, **kwargs):
        # Your TMDB API key
        API_KEY = 'f1a7cb142221998aff6216bca79f4bbc'
        BASE_URL = 'https://api.themoviedb.org/3'
        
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
                
                if data.get('results') and len(data['results']) > 0:
                    # Get the first result
                    tmdb_id = data['results'][0]['id']
                    
                    # Get external IDs (including IMDb ID)
                    external_url = f"{BASE_URL}/movie/{tmdb_id}/external_ids"
                    ext_response = requests.get(external_url, params={'api_key': API_KEY})
                    ext_data = ext_response.json()
                    
                    imdb_id = ext_data.get('imdb_id')
                    
                    if imdb_id:
                        movie.imdb_id = imdb_id
                        movie.save()
                        updated_count += 1
                        self.stdout.write(self.style.SUCCESS(f"  ✅ Added IMDb ID {imdb_id} for: {movie.title}"))
                    else:
                        not_found.append(movie.title)
                        self.stdout.write(self.style.WARNING(f"  ⚠️ No IMDb ID for: {movie.title}"))
                else:
                    not_found.append(movie.title)
                    self.stdout.write(self.style.WARNING(f"  ⚠️ Not found: {movie.title}"))
                    
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"  ❌ Error: {movie.title} - {str(e)}"))
        
        self.stdout.write(self.style.SUCCESS(f"\n✅ Added IMDb IDs for {updated_count} movies"))
        if not_found:
            self.stdout.write(self.style.WARNING(f"⚠️ No IMDb IDs for: {', '.join(not_found)}"))