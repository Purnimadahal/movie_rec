from django.core.management.base import BaseCommand
from movieapp.models import Industry, Movie

class Command(BaseCommand):
    help = 'Add Bollywood and Hollywood industries and update movies'
    
    def handle(self, *args, **kwargs):
        # Create industries
        bollywood, created = Industry.objects.get_or_create(name="Bollywood", code="BOL")
        hollywood, created = Industry.objects.get_or_create(name="Hollywood", code="HOL")
        
        self.stdout.write(f"Industries created: Bollywood, Hollywood")
        
        # List of Bollywood movies (add more as needed)
        bollywood_movies = [
            '3 Idiots', 'Dangal', 'PK', 'Bajrangi Bhaijaan', 'Sultan', 
            'Kabir Singh', 'Gully Boy', 'Andhadhun', 'Drishyam', 'Stree',
            'War', 'Dhoom', 'Chennai Express', 'Dilwale', 'Happy New Year',
            'Bharat', 'Zero', 'Sanju', 'Padmaavat', 'Bahubali',
            'KGF', 'RRR', 'Pushpa', 'Pathaan', 'Jawan',
            'Dil Chahta Hai', 'Zindagi Na Milegi Dobara', 'Yeh Jawaani Hai Deewani',
            'Kuch Kuch Hota Hai', 'Kabhi Khushi Kabhie Gham', 'Mohabbatein',
            'Sholay', 'Deewar', 'Don', 'Amar Akbar Anthony', 'Mughal-e-Azam'
        ]
        
        # List of Hollywood movies (add more as needed)
        hollywood_movies = [
            'The Shawshank Redemption', 'The Godfather', 'The Dark Knight',
            'Schindler\'s List', 'Forrest Gump', 'Fight Club', 'Goodfellas',
            'The Green Mile', 'The Pianist', 'American Beauty', 'The Social Network',
            'Inception', 'The Matrix', 'Gladiator', 'Mad Max: Fury Road',
            'John Wick', 'Die Hard', 'Terminator 2', 'The Raid', 'Mission: Impossible',
            'The Intouchables', 'Life is Beautiful', 'The Grand Budapest Hotel',
            'Superbad', 'The Hangover', 'Groundhog Day', 'Monty Python',
            'Bridesmaids', 'Interstellar', 'The Martian', 'Blade Runner 2049',
            'Arrival', 'Dune', 'The Prestige', 'Ex Machina',
            'The Silence of the Lambs', 'The Shining', 'Hereditary', 'Get Out',
            'The Exorcist', 'A Quiet Place', 'Titanic', 'The Notebook',
            'Eternal Sunshine', 'Pride and Prejudice', 'La La Land',
            'Se7en', 'Gone Girl', 'The Usual Suspects', 'Prisoners'
        ]
        
        # Update movies
        updated_count = 0
        for movie in Movie.objects.all():
            if movie.title in bollywood_movies:
                movie.industry = bollywood
                movie.save()
                updated_count += 1
                self.stdout.write(f"  {movie.title} -> Bollywood")
            elif movie.title in hollywood_movies:
                movie.industry = hollywood
                movie.save()
                updated_count += 1
                self.stdout.write(f"  {movie.title} -> Hollywood")
        
        self.stdout.write(self.style.SUCCESS(f'Updated {updated_count} movies with industry information'))