from django.core.management.base import BaseCommand
from movieapp.models import Movie

class Command(BaseCommand):
    help = 'Update movie poster URLs'
    
    def handle(self, *args, **kwargs):
        # Dictionary of movie posters (title -> poster_url)
        poster_urls = {
            # Bollywood Action Movies
            "Jawan": "https://m.media-amazon.com/images/M/MV5BZDM1MTU4YzgtMjIxZS00Y2NiLWI1ODMtZmU3NjQzMTQ3MjVlXkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_FMjpg_UX1000_.jpg",
            "War": "https://m.media-amazon.com/images/M/MV5BNzU4ZjQ1MjktZDIxYy00ODliLTk4YmEtNDc4MWM3YzI1MjU4XkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_FMjpg_UX1000_.jpg",
            "Pathaan": "https://m.media-amazon.com/images/M/MV5BMjQyNGIyY2YtYzMwNC00NDViLWExYzgtYzM3YjA0Y2IxYzFmXkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_FMjpg_UX1000_.jpg",
            "Don": "https://m.media-amazon.com/images/M/MV5BMTQxNzU2NTc5M15BMl5BanBnXkFtZTcwNzE2MTYzMQ@@._V1_FMjpg_UX1000_.jpg",
            "Tiger Zinda Hai": "https://m.media-amazon.com/images/M/MV5BMTU1ODQ4NjQ2OV5BMl5BanBnXkFtZTgwMTY0NDEyMzI@._V1_FMjpg_UX1000_.jpg",
            "Ghajini": "https://m.media-amazon.com/images/M/MV5BMTA1YzQzMTMtZTAxMC00YzFhLTg0MTYtYzBjZWNkZjQ4MjI2XkEyXkFqcGdeQXVyNDUzOTQ5MjY@._V1_FMjpg_UX1000_.jpg",
            "Singham": "https://m.media-amazon.com/images/M/MV5BMTU5NTYyNzA5MV5BMl5BanBnXkFtZTcwMjA1Nzc3Ng@@._V1_FMjpg_UX1000_.jpg",
            "Dhoom 3": "https://m.media-amazon.com/images/M/MV5BODU5ZjFlMTMtYzcyMS00YzJhLWE5NTctNzQ4NWQ5ZTVjZTU5XkEyXkFqcGdeQXVyNDUzOTQ5MjY@._V1_FMjpg_UX1000_.jpg",
            "Bang Bang": "https://m.media-amazon.com/images/M/MV5BMTk4NjE3ODk4Nl5BMl5BanBnXkFtZTgwNjc1NDM3MjE@._V1_FMjpg_UX1000_.jpg",
            "Baaghi": "https://m.media-amazon.com/images/M/MV5BMTg2MjA3NDk2N15BMl5BanBnXkFtZTgwODI5NTY3ODE@._V1_FMjpg_UX1000_.jpg",
            
            # Bollywood Comedy Movies
            "3 Idiots": "https://m.media-amazon.com/images/M/MV5BNTkyOGVjMGEtNmQzZi00NzFlLTlhOWQtODYyMDc2ZGJmYzFhXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "PK": "https://m.media-amazon.com/images/M/MV5BMTYzOTE2NjkxN15BMl5BanBnXkFtZTgwMDgzMTg0MzE@._V1_FMjpg_UX1000_.jpg",
            "Munna Bhai M.B.B.S.": "https://m.media-amazon.com/images/M/MV5BMzQ4MTBlYTQtMzJkYS00OGFjLTljZjQtMTg2YTBkNmI1MjQ5XkEyXkFqcGdeQXVyMTMxMTY0OTQ@._V1_FMjpg_UX1000_.jpg",
            "Lage Raho Munna Bhai": "https://m.media-amazon.com/images/M/MV5BNWJlYmI0Y2MtYzY3ZS00YzM3LWI5YTUtMTUzMjYwNTM5Y2E5XkEyXkFqcGdeQXVyNDUzOTQ5MjY@._V1_FMjpg_UX1000_.jpg",
            "Hera Pheri": "https://m.media-amazon.com/images/M/MV5BNDA3YWUwNjAtNDI3OS00YmNlLTg5MTMtNzA3ODI5N2IxZjUyXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_FMjpg_UX1000_.jpg",
            "Andaz Apna Apna": "https://m.media-amazon.com/images/M/MV5BNzYxNWJjOTMtZTRhMi00ZTNhLWFjYjQtZjU1MjE4ZWIzYzMyXkEyXkFqcGdeQXVyODk1MzE5NDA@._V1_FMjpg_UX1000_.jpg",
            "Golmaal: Fun Unlimited": "https://m.media-amazon.com/images/M/MV5BMTk2MjEwOTc1M15BMl5BanBnXkFtZTcwMjA2MzI1MQ@@._V1_FMjpg_UX1000_.jpg",
            "Chup Chup Ke": "https://m.media-amazon.com/images/M/MV5BZmI1YWIwMzYtYzVkMi00MDU4LThhMTgtN2QxMTVjNTQ0YzMwXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_FMjpg_UX1000_.jpg",
            "Bhool Bhulaiyaa": "https://m.media-amazon.com/images/M/MV5BMjE1MjA3Mzc2Nl5BMl5BanBnXkFtZTcwMTI2MzQ0MQ@@._V1_FMjpg_UX1000_.jpg",
            "Stree": "https://m.media-amazon.com/images/M/MV5BMjk4NGZiMzAtODllOC00MzU5LWEwZGMtNjZjYzFhZjY3YjM5XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_FMjpg_UX1000_.jpg",
            
            # Bollywood Drama Movies
            "Dangal": "https://m.media-amazon.com/images/M/MV5BMTQ4MzQzMzM2Nl5BMl5BanBnXkFtZTgwMTQ1NzU3MDI@._V1_FMjpg_UX1000_.jpg",
            "Taare Zameen Par": "https://m.media-amazon.com/images/M/MV5BMDhjZWViN2MtNzgxOS00NmI4LThiZDQtZWI3MDc4YzAyMzFmXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_FMjpg_UX1000_.jpg",
            "Bajrangi Bhaijaan": "https://m.media-amazon.com/images/M/MV5BMjE1NjQ5ODc2NV5BMl5BanBnXkFtZTgwOTM5ODIxNjE@._V1_FMjpg_UX1000_.jpg",
            "Gully Boy": "https://m.media-amazon.com/images/M/MV5BZDkzMTQ1YTMtMDE5NC00N2Q1LWI4MTEtNTYzNGI1NTViNWI1XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_FMjpg_UX1000_.jpg",
            "Swades": "https://m.media-amazon.com/images/M/MV5BYzExOTcwNjYtZTljMC00YTQ2LWI2YjYtNWFlYzQ0YTJhNzJmXkEyXkFqcGdeQXVyNjQ2MjQ5NzM@._V1_FMjpg_UX1000_.jpg",
            "Black": "https://m.media-amazon.com/images/M/MV5BZTgxZjc1ZDQtNzE4Ny00MjMwLThlYzQtOGQ1ZTA4Y2RhYzA3XkEyXkFqcGdeQXVyNDUzOTQ5MjY@._V1_FMjpg_UX1000_.jpg",
            "Rang De Basanti": "https://m.media-amazon.com/images/M/MV5BMTUxNTQ3NjM5MV5BMl5BanBnXkFtZTcwOTg4NjQ3MQ@@._V1_FMjpg_UX1000_.jpg",
            "Udaan": "https://m.media-amazon.com/images/M/MV5BNDMwMDcyMDktNDI5MC00YmNkLThhYzUtY2Q5YjUyMTQ5MjNlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Queen": "https://m.media-amazon.com/images/M/MV5BNWYyOWRlOWItZWM5MS00ZjJkLWI0MTUtYTE3NTI5MDAwYjgyXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_FMjpg_UX1000_.jpg",
            "Article 15": "https://m.media-amazon.com/images/M/MV5BZTYwYzY1OTEtM2I2OC00ZWRmLWIyMWItYjM1OTAxYjI0YjQzXkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_FMjpg_UX1000_.jpg",
            
            # Bollywood Romance Movies
            "Dilwale Dulhania Le Jayenge": "https://m.media-amazon.com/images/M/MV5BMDQ2ZmE2NTMtZDE2Zi00Y2U5LTk1NDItOW81YTk0YzM5MWM3XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_FMjpg_UX1000_.jpg",
            "Jab We Met": "https://m.media-amazon.com/images/M/MV5BMTMyOTk4MjY4Nl5BMl5BanBnXkFtZTcwODUyNTA4Mg@@._V1_FMjpg_UX1000_.jpg",
            "Yeh Jawaani Hai Deewani": "https://m.media-amazon.com/images/M/MV5BODA4MjMxODA3Ml5BMl5BanBnXkFtZTgwNTU2NzIxNzE@._V1_FMjpg_UX1000_.jpg",
            "Barfi!": "https://m.media-amazon.com/images/M/MV5BMTQzMTEyODY2M15BMl5BanBnXkFtZTcwMjQ5MzU2OA@@._V1_FMjpg_UX1000_.jpg",
            "Ae Dil Hai Mushkil": "https://m.media-amazon.com/images/M/MV5BZGI5MjBmYzYtMzJhZi00NGI1LTk3NjItZDY0ZWRlMjQxYzY1XkEyXkFqcGdeQXVyNTA4NzY1MzY@._V1_FMjpg_UX1000_.jpg",
            "Rockstar": "https://m.media-amazon.com/images/M/MV5BMTc4NjQ4MzU4Nl5BMl5BanBnXkFtZTcwNjY2NTQ5Ng@@._V1_FMjpg_UX1000_.jpg",
            "Love Aaj Kal": "https://m.media-amazon.com/images/M/MV5BZjY4YjBjZjQtYzRlNy00MTEzLWI5YzgtYjkwYzE3NjcxYmVhXkEyXkFqcGdeQXVyNjQ2MjQ5NzM@._V1_FMjpg_UX1000_.jpg",
            "Tamasha": "https://m.media-amazon.com/images/M/MV5BMTQwMjM3MTU4Ml5BMl5BanBnXkFtZTgwMzkwMzAwNjE@._V1_FMjpg_UX1000_.jpg",
            
            # Bollywood Thriller Movies
            "Drishyam": "https://m.media-amazon.com/images/M/MV5BYmJhZmJlYTItZmZlNy06ZTk0LWI0ZWYtYjQ1MmJlODYzYjk2XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_FMjpg_UX1000_.jpg",
            "Andhadhun": "https://m.media-amazon.com/images/M/MV5BZWZhMjhhZmYtOTAxOC00NDhhLTgxMzktZjM5ZTVlM2E5MWIyXkEyXkFqcGdeQXVyNDY5MTUyNjU@._V1_FMjpg_UX1000_.jpg",
            "Kahaani": "https://m.media-amazon.com/images/M/MV5BMTQ1NDI0NzkyOF5BMl5BanBnXkFtZTcwNzAyNzE2Nw@@._V1_FMjpg_UX1000_.jpg",
            "Talaash": "https://m.media-amazon.com/images/M/MV5BMTQ1OTQ1ODg0OF5BMl5BanBnXkFtZTcwNTc2NDI2OA@@._V1_FMjpg_UX1000_.jpg",
            "Special 26": "https://m.media-amazon.com/images/M/MV5BMTQ1NDI5MjMzNF5BMl5BanBnXkFtZTcwMTc0MDQwOQ@@._V1_FMjpg_UX1000_.jpg",
            "A Wednesday": "https://m.media-amazon.com/images/M/MV5BOTcwMzdiMWItMjZlOS00MzAzLTg5OTItNTA4OGYyMjBhMmRiXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_FMjpg_UX1000_.jpg",
            "Raat Akeli Hai": "https://m.media-amazon.com/images/M/MV5BZDEwYzU4YzMtZjU5Yy00MmU3LWI3ZmItNWQwYTU4ZDA1MzE5XkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_FMjpg_UX1000_.jpg",
            
            # Hollywood Action Movies
            "The Dark Knight": "https://m.media-amazon.com/images/M/MV5BMTMxNTMwODM0NF5BMl5BanBnXkFtZTcwODAyMTk2Mw@@._V1_FMjpg_UX1000_.jpg",
            "Inception": "https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_FMjpg_UX1000_.jpg",
            "The Matrix": "https://m.media-amazon.com/images/M/MV5BNzQzOTk3OTAtNDQ0Zi00ZTVkLWI0MTEtMDllZjNkYzNjNTc4L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Gladiator": "https://m.media-amazon.com/images/M/MV5BMDliMmNhNDEtODUyOS00MjNlLTgxODEtN2U3NzIxMGVkZTA1L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Mad Max: Fury Road": "https://m.media-amazon.com/images/M/MV5BN2EwM2I5OWMtMGQyMi00Zjg1LWJkNTctZTdjYTA4OGUwZjMyXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_FMjpg_UX1000_.jpg",
            "John Wick": "https://m.media-amazon.com/images/M/MV5BMTU2NjA1ODgzMF5BMl5BanBnXkFtZTgwMTM2MTI4MjE@._V1_FMjpg_UX1000_.jpg",
            "Die Hard": "https://m.media-amazon.com/images/M/MV5BZjRlNDUxZjAtOGQ4OC00OTNlLTgxNmQtYTBmMDgwZmNmNjkxXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_FMjpg_UX1000_.jpg",
            "Terminator 2": "https://m.media-amazon.com/images/M/MV5BMGU2NzRmZjUtOGUxYS00ZjdjLWEwZWItY2NlM2JhNjkxNTFmXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "The Raid": "https://m.media-amazon.com/images/M/MV5BMTk5MzU2NzY1Nl5BMl5BanBnXkFtZTcwNjY3NDc0Nw@@._V1_FMjpg_UX1000_.jpg",
            "Mission: Impossible - Fallout": "https://m.media-amazon.com/images/M/MV5BNjRlZmM0ODktY2RjNS00ZDdjLWJhZGYtNDljNWZkMGM5YTg3XkEyXkFqcGdeQXVyNjAwMjI5MDk@._V1_FMjpg_UX1000_.jpg",
            
            # Hollywood Comedy Movies
            "The Intouchables": "https://m.media-amazon.com/images/M/MV5BMTYxNDA3MDQwNl5BMl5BanBnXkFtZTcwNTU4Mzc1Nw@@._V1_FMjpg_UX1000_.jpg",
            "Life is Beautiful": "https://m.media-amazon.com/images/M/MV5BYmJmM2Q4NmMtYThmNC00ZjRlLThjNDAtODg1ZDQwMzI1YjgyXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_FMjpg_UX1000_.jpg",
            "The Grand Budapest Hotel": "https://m.media-amazon.com/images/M/MV5BMzM5NjUxOTEyMl5BMl5BanBnXkFtZTgwNjEyMDM0MDE@._V1_FMjpg_UX1000_.jpg",
            "Superbad": "https://m.media-amazon.com/images/M/MV5BMTc0NjIyMjA2OF5BMl5BanBnXkFtZTcwMzIxNDE1MQ@@._V1_FMjpg_UX1000_.jpg",
            "The Hangover": "https://m.media-amazon.com/images/M/MV5BNGQwZjg5YmYtY2VkNC00NzliLTljYTctNzI5NmU3MjE2ODQzXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_FMjpg_UX1000_.jpg",
            "Groundhog Day": "https://m.media-amazon.com/images/M/MV5BZWIxNzM5YzQtY2FmMS00Yjc3LWI1ZjUtNGVjMjMzZTIxZTIxXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Monty Python and the Holy Grail": "https://m.media-amazon.com/images/M/MV5BN2IyNTE4YzUtZWU0Mi00MGIwLTgyMmQtMzQ4YzQxYWNlYWE2XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Bridesmaids": "https://m.media-amazon.com/images/M/MV5BMjAyOTMyMzUxNl5BMl5BanBnXkFtZTcwODI4MzE0NA@@._V1_FMjpg_UX1000_.jpg",
            
            # Hollywood Drama Movies
            "The Shawshank Redemption": "https://m.media-amazon.com/images/M/MV5BNDE3ODcxYzMtY2YzZC00NmNlLWJiNDMtZDViZWM2MzIxZDYwXkEyXkFqcGdeQXVyNjAwNDUxODI@._V1_FMjpg_UX1000_.jpg",
            "The Godfather": "https://m.media-amazon.com/images/M/MV5BM2MyNjYxNmUtYTAwNi00MTYxLWJmNWYtYzZlODY3ZTk3OTFlXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_FMjpg_UX1000_.jpg",
            "Schindler's List": "https://m.media-amazon.com/images/M/MV5BNDE4OTMxMTctNmRhYy00NWE2LTg3YzItYTk3M2UwOTU5Njg4XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Forrest Gump": "https://m.media-amazon.com/images/M/MV5BNWIwODRlZTUtY2U3ZS00Yzg1LWJhNzYtMmZiYmEyNmU1NjMzXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_FMjpg_UX1000_.jpg",
            "Fight Club": "https://m.media-amazon.com/images/M/MV5BNDIzNDU0YzEtYzE5Ni00ZjdkLTk1NjQtY2M3ZjQ1MTI3NDQxXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Goodfellas": "https://m.media-amazon.com/images/M/MV5BY2NkZjEzMDgtN2RjYy00YzM1LWI4ZmQtMjIwYjFjNmI3ZGEwXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_FMjpg_UX1000_.jpg",
            "The Green Mile": "https://m.media-amazon.com/images/M/MV5BMTUxMzQyNjA5MF5BMl5BanBnXkFtZTYwOTU2NTY3._V1_FMjpg_UX1000_.jpg",
            "The Pianist": "https://m.media-amazon.com/images/M/MV5BOWRiZDIxZjktMTA1NC00MDQ2LWEzMjUtMTE3NjFjMGU0NTZkXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "American Beauty": "https://m.media-amazon.com/images/M/MV5BM2MxYzE4YzMtNTQ5MS00MjU2LWJlNmQtMjIwYzE3YzE2MjQ5XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "The Social Network": "https://m.media-amazon.com/images/M/MV5BOGUyZDUxZjEtMmIzMC00MzlmLTg4MGItZWJmMzBhZjE0Mjc1XkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_FMjpg_UX1000_.jpg",
            
            # Hollywood Thriller Movies
            "Se7en": "https://m.media-amazon.com/images/M/MV5BOTUwODM5MTctZjczMi00OTk4LTg3NWUtNmVhMTAzNTNjYjcyXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Gone Girl": "https://m.media-amazon.com/images/M/MV5BMTk0MDQ3MzAzOV5BMl5BanBnXkFtZTgwNzU1NzE3MjE@._V1_FMjpg_UX1000_.jpg",
            "The Usual Suspects": "https://m.media-amazon.com/images/M/MV5BYTViNjMyNmUtNDFkNC00ZDRlLThmMDUtZDU2YWE4NGI2ZjVmXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "Prisoners": "https://m.media-amazon.com/images/M/MV5BMTg0NTIzMjQ1NV5BMl5BanBnXkFtZTcwNDc3MzM5OQ@@._V1_FMjpg_UX1000_.jpg",
            "The Silence of the Lambs": "https://m.media-amazon.com/images/M/MV5BNjNhZTk0ZmEtNjJhMi00YzFlLWE1MmEtYzM1M2ZmMGMwMTU4XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
            "The Shining": "https://m.media-amazon.com/images/M/MV5BZWFlYmY2MGEtZjVkYS00YzU4LTg0YjQtYzY1ZGE3NTA5NGQxXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_FMjpg_UX1000_.jpg",
        }
        
        updated_count = 0
        not_found = []
        
        for title, url in poster_urls.items():
            try:
                movie = Movie.objects.get(title=title)
                movie.poster_url = url
                movie.save()
                updated_count += 1
                self.stdout.write(f"✅ Updated: {title}")
            except Movie.DoesNotExist:
                not_found.append(title)
                self.stdout.write(f"❌ Not found: {title}")
        
        self.stdout.write(self.style.SUCCESS(f"\n✅ Total updated: {updated_count} movies"))
        
        if not_found:
            self.stdout.write(self.style.WARNING(f"\n⚠️ Movies not found: {', '.join(not_found)}"))