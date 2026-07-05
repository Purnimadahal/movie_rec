from django.core.management.base import BaseCommand
from movieapp.models import Movie

class Command(BaseCommand):
    help = 'Add placeholder image URLs'
    
    def handle(self, *args, **kwargs):
        for movie in Movie.objects.all():
            # Use placeholder images from placeholder.picsum
            movie.poster_url = f"https://picsum.photos/seed/movie{movie.id}/300/450"
            movie.save()
            self.stdout.write(f"✅ Updated: {movie.title}")
        
        self.stdout.write(self.style.SUCCESS(f'🎬 Updated {Movie.objects.count()} movies with placeholder URLs'))