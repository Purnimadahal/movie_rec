from django.core.management.base import BaseCommand
from movieapp.models import Movie, Genre

class Command(BaseCommand):
    help = 'Import movies into the database'
    
    def handle(self, *args, **kwargs):
        # Clear existing data
        self.stdout.write('Clearing existing data...')
        Movie.objects.all().delete()
        Genre.objects.all().delete()
        
        # Expanded movie data with poster URLs and better descriptions
        movies_data = [
            # Drama (10 movies)
            {
                "title": "The Shawshank Redemption", 
                "year": 1994, 
                "rating": 9.3, 
                "genre": "Drama", 
                "description": "Andy Dufresne, a successful banker, is wrongly convicted of murder and sent to Shawshank Prison. Over two decades, he forms an unlikely friendship with fellow prisoner Red and finds a way to maintain hope and dignity in the face of brutal conditions.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNDE3ODcxYzMtY2YzZC00NmNlLWJiNDMtZDViZWM2MzIxZDYwXkEyXkFqcGdeQXVyNjAwNDUxODI@._V1_.jpg"
            },
            {
                "title": "The Godfather", 
                "year": 1972, 
                "rating": 9.2, 
                "genre": "Drama", 
                "description": "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son. This epic story of family, power, and betrayal spans a decade and features one of cinema's most memorable performances.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BM2MyNjYxNmUtYTAwNi00MTYxLWJmNWYtYzZlODY3ZTk3OTFlXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_.jpg"
            },
            {
                "title": "Schindler's List", 
                "year": 1993, 
                "rating": 9.0, 
                "genre": "Drama", 
                "description": "Oskar Schindler, a German businessman, starts a factory to employ Jewish workers during World War II. As the horrors of the Holocaust unfold, Schindler's perspective shifts from profit to humanity as he risks everything to save over a thousand lives.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNDE4OTMxMTctNmRhYy00NWE2LTg3YzItYTk3M2UwOTU5Njg4XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Forrest Gump", 
                "year": 1994, 
                "rating": 8.8, 
                "genre": "Drama", 
                "description": "Forrest Gump, a man with a low IQ, accidentally influences several key historical events in the 20th century while searching for his childhood sweetheart. His journey through life reveals that anyone can achieve the extraordinary.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNWIwODRlZTUtY2U3ZS00Yzg1LWJhNzYtMmZiYmEyNmU1NjMzXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_.jpg"
            },
            {
                "title": "Fight Club", 
                "year": 1999, 
                "rating": 8.8, 
                "genre": "Drama", 
                "description": "An insomniac office worker and a devilish soap maker form an underground fight club that evolves into something much more. A darkly satirical examination of modern masculinity and consumer culture.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNDIzNDU0YzEtYzE5Ni00ZjdkLTk1NjQtY2M3ZjQ1MTI3NDQxXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Goodfellas", 
                "year": 1990, 
                "rating": 8.7, 
                "genre": "Drama", 
                "description": "The story of Henry Hill and his life in the mob, covering his relationship with his partners and the police. A gritty, unflinching look at the rise and fall of a gangster that defined the modern crime genre.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BY2NkZjEzMDgtN2RjYy00YzM1LWI4ZmQtMjIwYjFjNmI3ZGEwXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_.jpg"
            },
            {
                "title": "The Green Mile", 
                "year": 1999, 
                "rating": 8.6, 
                "genre": "Drama", 
                "description": "A death row corrections officer discovers that one of his inmates possesses a mysterious healing power. This supernatural drama explores themes of compassion, justice, and the human spirit.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTUxMzQyNjA5MF5BMl5BanBnXkFtZTYwOTU2NTY3._V1_.jpg"
            },
            {
                "title": "The Pianist", 
                "year": 2002, 
                "rating": 8.5, 
                "genre": "Drama", 
                "description": "A Polish Jewish musician struggles to survive the destruction of the Warsaw ghetto during World War II. Based on the true story of Władysław Szpilman, this film captures the triumph of art over despair.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BOWRiZDIxZjktMTA1NC00MDQ2LWEzMjUtMTE3NjFjMGU0NTZkXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "American Beauty", 
                "year": 1999, 
                "rating": 8.3, 
                "genre": "Drama", 
                "description": "A middle-aged father, tired of his mundane life, develops an obsession with his daughter's best friend. This darkly comedic drama explores the search for beauty and meaning in suburban America.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BM2MxYzE4YzMtNTQ5MS00MjU2LWJlNmQtMjIwYzE3YzE2MjQ5XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "The Social Network", 
                "year": 2010, 
                "rating": 7.7, 
                "genre": "Drama", 
                "description": "Harvard student Mark Zuckerberg creates Facebook and becomes the youngest billionaire, but finds himself entangled in legal battles with those who claim he stole their idea. A modern tale of ambition, betrayal, and the cost of success.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BOGUyZDUxZjEtMmIzMC00MzlmLTg4MGItZWJmMzBhZjE0Mjc1XkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_.jpg"
            },
            
            # Action (10 movies)
            {
                "title": "The Dark Knight", 
                "year": 2008, 
                "rating": 9.0, 
                "genre": "Action", 
                "description": "Batman faces his greatest challenge yet when the Joker, a chaotic criminal mastermind, plunges Gotham City into anarchy. This groundbreaking superhero film explores themes of chaos, morality, and the fine line between hero and villain.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTMxNTMwODM0NF5BMl5BanBnXkFtZTcwODAyMTk2Mw@@._V1_.jpg"
            },
            {
                "title": "Inception", 
                "year": 2010, 
                "rating": 8.8, 
                "genre": "Action", 
                "description": "A skilled thief who enters people's dreams to steal their secrets is offered a chance to have his criminal record erased if he can successfully plant an idea in someone's mind. A visually stunning exploration of dreams within dreams.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_.jpg"
            },
            {
                "title": "The Matrix", 
                "year": 1999, 
                "rating": 8.7, 
                "genre": "Action", 
                "description": "A computer hacker learns that reality as he knows it is a simulation created by intelligent machines, and joins a rebellion to free humanity. A revolutionary film that redefined action cinema with its groundbreaking visual effects.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNzQzOTk3OTAtNDQ0Zi00ZTVkLWI0MTEtMDllZjNkYzNjNTc4L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Gladiator", 
                "year": 2000, 
                "rating": 8.5, 
                "genre": "Action", 
                "description": "A betrayed Roman general seeks revenge against the corrupt emperor who murdered his family and sent him into slavery. This epic historical drama combines breathtaking action with a powerful story of honor and redemption.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMDliMmNhNDEtODUyOS00MjNlLTgxODEtN2U3NzIxMGVkZTA1L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Mad Max: Fury Road", 
                "year": 2015, 
                "rating": 8.1, 
                "genre": "Action", 
                "description": "In a post-apocalyptic wasteland, a drifter joins forces with a rebel warrior to escape a tyrannical warlord and his army. A non-stop adrenaline rush with some of the most impressive practical stunts ever filmed.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BN2EwM2I5OWMtMGQyMi00Zjg1LWJkNTctZTdjYTA4OGUwZjMyXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_.jpg"
            },
            {
                "title": "John Wick", 
                "year": 2014, 
                "rating": 7.4, 
                "genre": "Action", 
                "description": "A retired hitman is forced back into the criminal underworld when a group of thugs steals his car and kills his dog—the last gift from his late wife. A stylish, kinetic action film that revitalized the genre.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTU2NjA1ODgzMF5BMl5BanBnXkFtZTgwMTM2MTI4MjE@._V1_.jpg"
            },
            {
                "title": "Die Hard", 
                "year": 1988, 
                "rating": 8.2, 
                "genre": "Action", 
                "description": "A New York cop finds himself in a Los Angeles skyscraper when terrorists take it over during a Christmas party. He must single-handedly save the hostages and stop the criminals in this quintessential action thriller.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZjRlNDUxZjAtOGQ4OC00OTNlLTgxNmQtYTBmMDgwZmNmNjkxXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_.jpg"
            },
            {
                "title": "Terminator 2", 
                "year": 1991, 
                "rating": 8.5, 
                "genre": "Action", 
                "description": "A cyborg assassin is sent back in time to protect a young John Connor from a more advanced, shape-shifting model. A landmark film in visual effects and action choreography.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMGU2NzRmZjUtOGUxYS00ZjdjLWEwZWItY2NlM2JhNjkxNTFmXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "The Raid", 
                "year": 2011, 
                "rating": 7.6, 
                "genre": "Action", 
                "description": "A SWAT team becomes trapped in a tenement run by a ruthless mobster and must fight for their lives. Features some of the most intense and well-choreographed martial arts action ever put on film.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTk5MzU2NzY1Nl5BMl5BanBnXkFtZTcwNjY3NDc0Nw@@._V1_.jpg"
            },
            {
                "title": "Mission: Impossible - Fallout", 
                "year": 2018, 
                "rating": 7.7, 
                "genre": "Action", 
                "description": "Ethan Hunt and his IMF team race against time to prevent a global catastrophe after a mission goes wrong. Features breathtaking practical stunts, including Tom Cruise actually flying a helicopter.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNjRlZmM0ODktY2RjNS00ZDdjLWJhZGYtNDljNWZkMGM5YTg3XkEyXkFqcGdeQXVyNjAwMjI5MDk@._V1_.jpg"
            },
            
            # Comedy (8 movies)
            {
                "title": "The Intouchables", 
                "year": 2011, 
                "rating": 8.5, 
                "genre": "Comedy", 
                "description": "A wealthy quadriplegic hires a young man from the projects as his caregiver, and they form an unlikely friendship that transcends class and race. A heartwarming true story about the healing power of friendship.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTYxNDA3MDQwNl5BMl5BanBnXkFtZTcwNTU4Mzc1Nw@@._V1_.jpg"
            },
            {
                "title": "Life is Beautiful", 
                "year": 1997, 
                "rating": 8.6, 
                "genre": "Comedy", 
                "description": "A Jewish man uses his imagination to convince his young son that their time in a concentration camp is actually an elaborate game, with the prize being a real tank. A masterpiece of balancing humor and tragedy.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BYmJmM2Q4NmMtYThmNC00ZjRlLThjNDAtODg1ZDQwMzI1YjgyXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_.jpg"
            },
            {
                "title": "The Grand Budapest Hotel", 
                "year": 2014, 
                "rating": 8.1, 
                "genre": "Comedy", 
                "description": "A legendary concierge at a famous European hotel is framed for murder, leading to a madcap adventure involving a stolen painting, a family feud, and a prison break. A visually stunning and witty caper.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMzM5NjUxOTEyMl5BMl5BanBnXkFtZTgwNjEyMDM0MDE@._V1_.jpg"
            },
            {
                "title": "Superbad", 
                "year": 2007, 
                "rating": 7.6, 
                "genre": "Comedy", 
                "description": "Two high school seniors navigate one crazy night of partying, trying to buy alcohol for a party in the hopes of impressing their crushes before graduation. A hilarious and surprisingly heartfelt teen comedy.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTc0NjIyMjA2OF5BMl5BanBnXkFtZTcwMzIxNDE1MQ@@._V1_.jpg"
            },
            {
                "title": "The Hangover", 
                "year": 2009, 
                "rating": 7.7, 
                "genre": "Comedy", 
                "description": "Three friends wake up after a bachelor party in Las Vegas with no memory of the night before and the groom missing. They must retrace their steps to find him before the wedding.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNGQwZjg5YmYtY2VkNC00NzliLTljYTctNzI5NmU3MjE2ODQzXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_.jpg"
            },
            {
                "title": "Groundhog Day", 
                "year": 1993, 
                "rating": 8.0, 
                "genre": "Comedy", 
                "description": "A cynical TV weatherman finds himself reliving the same day over and over again. He uses his predicament to better himself and win the heart of his producer in this classic comedy about redemption.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZWIxNzM5YzQtY2FmMS00Yjc3LWI1ZjUtNGVjMjMzZTIxZTIxXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Monty Python and the Holy Grail", 
                "year": 1975, 
                "rating": 8.2, 
                "genre": "Comedy", 
                "description": "King Arthur and his knights embark on a quest for the Holy Grail, encountering absurd obstacles including killer rabbits, taunting Frenchmen, and the Knights Who Say Ni. A landmark in surreal comedy.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BN2IyNTE4YzUtZWU0Mi00MGIwLTgyMmQtMzQ4YzQxYWNlYWE2XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Bridesmaids", 
                "year": 2011, 
                "rating": 6.8, 
                "genre": "Comedy", 
                "description": "A woman's life falls apart as she competes with a perfect bridesmaid for the affections of her best friend. A hilarious and surprisingly poignant look at female friendship and competition.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjAyOTMyMzUxNl5BMl5BanBnXkFtZTcwODI4MzE0NA@@._V1_.jpg"
            },
            
            # Sci-Fi (7 movies)
            {
                "title": "Interstellar", 
                "year": 2014, 
                "rating": 8.6, 
                "genre": "Sci-Fi", 
                "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival as Earth faces an environmental collapse. A visually stunning exploration of love, time, and the human spirit.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZjdkOTU3MDktN2IxOS00OExyLTYzMC1mMWQ5NWzIwXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_.jpg"
            },
            {
                "title": "The Martian", 
                "year": 2015, 
                "rating": 8.0, 
                "genre": "Sci-Fi", 
                "description": "An astronaut is mistakenly left behind on Mars and must use his ingenuity to survive while NASA races against time to rescue him. A celebration of science, problem-solving, and human determination.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTc2MTQ3MDA1Nl5BMl5BanBnXkFtZTgwODA3OTI4NjE@._V1_.jpg"
            },
            {
                "title": "Blade Runner 2049", 
                "year": 2017, 
                "rating": 8.0, 
                "genre": "Sci-Fi", 
                "description": "A new blade runner unearths a long-buried secret that could plunge what's left of society into chaos, leading him to search for the former blade runner Rick Deckard. A visually breathtaking sequel.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNzA1Njg4NzYxOV5BMl5BanBnXkFtZTgwODk5NjU3MzI@._V1_.jpg"
            },
            {
                "title": "Arrival", 
                "year": 2016, 
                "rating": 7.9, 
                "genre": "Sci-Fi", 
                "description": "A linguist is recruited by the military to communicate with alien visitors whose language challenges our perception of time itself. A thoughtful, philosophical take on first contact.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTExMzU0ODcxNDheQTJeQWpwZ15BbWU4MDU1OTI4MzAy._V1_.jpg"
            },
            {
                "title": "Dune", 
                "year": 2021, 
                "rating": 8.0, 
                "genre": "Sci-Fi", 
                "description": "A noble family becomes embroiled in a war for control over the galaxy's most valuable asset while its heir, Paul Atreides, unlocks his destiny. An epic adaptation of the classic sci-fi novel.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BN2FjNmEyNWMtYzM0ZS00NjIyLTg5YzYtYThlMGVjNzE1OGViXkEyXkFqcGdeQXVyMTkxNjUyNQ@@._V1_.jpg"
            },
            {
                "title": "The Prestige", 
                "year": 2006, 
                "rating": 8.5, 
                "genre": "Sci-Fi", 
                "description": "Two rival magicians in Victorian England engage in a bitter rivalry that escalates into obsession and dangerous scientific experimentation. A dark, twist-filled exploration of sacrifice and deception.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjA4NDI0MTIxNF5BMl5BanBnXkFtZTYwNTM0MzY2._V1_.jpg"
            },
            {
                "title": "Ex Machina", 
                "year": 2014, 
                "rating": 7.7, 
                "genre": "Sci-Fi", 
                "description": "A young programmer is selected to participate in a groundbreaking experiment involving a humanoid AI. A tense, intimate thriller about consciousness, manipulation, and what it means to be human.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTUxNzc0OTIxMV5BMl5BanBnXkFtZTgwNDI3NzU2NDE@._V1_.jpg"
            },
            
            # Horror (6 movies)
            {
                "title": "The Silence of the Lambs", 
                "year": 1991, 
                "rating": 8.6, 
                "genre": "Horror", 
                "description": "A young FBI trainee seeks the help of an imprisoned cannibalistic serial killer to catch another killer who skins his victims. A psychological horror masterpiece that redefined the genre.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNjNhZTk0ZmEtNjJhMi00YzFlLWE1MmEtYzM1M2ZmMGMwMTU4XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "The Shining", 
                "year": 1980, 
                "rating": 8.4, 
                "genre": "Horror", 
                "description": "A family heads to an isolated hotel for the winter where a mysterious presence influences the father into violence. Stanley Kubrick's masterpiece of psychological horror remains deeply unsettling.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZWFlYmY2MGEtZjVkYS00YzU4LTg0YjQtYzY1ZGE3NTA5NGQxXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_.jpg"
            },
            {
                "title": "Hereditary", 
                "year": 2018, 
                "rating": 7.3, 
                "genre": "Horror", 
                "description": "A grieving family discovers dark secrets about their ancestry after the death of their secretive grandmother. A modern horror classic that builds dread with masterful precision.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BOTU5MDg3OGItZWQ1Ny00ZGVmLTg2YTUtMzBkYzQwYzllMzM2XkEyXkFqcGdeQXVyMTc4MzI2NQ@@._V1_.jpg"
            },
            {
                "title": "Get Out", 
                "year": 2017, 
                "rating": 7.7, 
                "genre": "Horror", 
                "description": "A young Black man visits his white girlfriend's affluent family estate, where he uncovers a disturbing secret. A brilliant social thriller that blends horror with sharp social commentary.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjUxMDQwNjcyNl5BMl5BanBnXkFtZTgwNzcwMzc0MTI@._V1_.jpg"
            },
            {
                "title": "The Exorcist", 
                "year": 1973, 
                "rating": 8.1, 
                "genre": "Horror", 
                "description": "A young girl is possessed by a demonic entity, forcing her mother to seek the help of two priests. Still terrifying decades later, this film remains the gold standard for supernatural horror.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BYWJmZjYzMzQtY2YwNS00YTY3LWJmZjgtMDBlMTYxMDEyYzU4XkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_.jpg"
            },
            {
                "title": "A Quiet Place", 
                "year": 2018, 
                "rating": 7.5, 
                "genre": "Horror", 
                "description": "A family must live in silence to avoid blind monsters with ultra-sensitive hearing. A masterclass in tension-building that relies on sound design and performances.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjI0MDMzNTQ0M15BMl5BanBnXkFtZTgwMTM5NzM1NDM@._V1_.jpg"
            },
            
            # Romance (5 movies)
            {
                "title": "Titanic", 
                "year": 1997, 
                "rating": 7.9, 
                "genre": "Romance", 
                "description": "A young aristocrat falls in love with a kind but poor artist aboard the luxurious, ill-fated R.M.S. Titanic. An epic romance set against one of history's greatest tragedies.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMDdmZGU3NDQtY2E5My00ZTliLWIzOTUtMTY4ZGI1YjdiNjk3XkEyXkFqcGdeQXVyNTA4NzY1MzY@._V1_.jpg"
            },
            {
                "title": "The Notebook", 
                "year": 2004, 
                "rating": 7.8, 
                "genre": "Romance", 
                "description": "A poor yet passionate young man falls in love with a rich young woman, giving her a lifetime of love and devotion despite the challenges they face. The quintessential modern romantic drama.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTk3OTM5Njg5M15BMl5BanBnXkFtZTYwMzA0ODI3._V1_.jpg"
            },
            {
                "title": "Eternal Sunshine of the Spotless Mind", 
                "year": 2004, 
                "rating": 8.3, 
                "genre": "Romance", 
                "description": "A couple undergoes a procedure to erase each other from their memories after a painful breakup, only to discover the value of their love. A surreal and deeply moving exploration of love and memory.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTY4NzcwODg3Nl5BMl5BanBnXkFtZTcwNTEwOTMyMw@@._V1_.jpg"
            },
            {
                "title": "Pride and Prejudice", 
                "year": 2005, 
                "rating": 7.8, 
                "genre": "Romance", 
                "description": "The lively Elizabeth Bennet must navigate issues of manners, upbringing, and morality in her growing relationship with the proud Mr. Darcy. A beautifully crafted adaptation of Jane Austen's classic.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTA1NDQ3NTcyOTNeQTJeQWpwZ15BbWU3MDA0MzA4MzE@._V1_.jpg"
            },
            {
                "title": "La La Land", 
                "year": 2016, 
                "rating": 8.0, 
                "genre": "Romance", 
                "description": "A jazz pianist and an aspiring actress fall in love while pursuing their dreams in Los Angeles. A modern musical that captures the joy and heartbreak of following your passion.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMzUzNDM2NzM2MV5BMl5BanBnXkFtZTgwNTM3NTg4OTE@._V1_.jpg"
            },
            
            # Thriller (4 movies)
            {
                "title": "Se7en", 
                "year": 1995, 
                "rating": 8.6, 
                "genre": "Thriller", 
                "description": "Two detectives hunt a serial killer who uses the seven deadly sins as his motives. A dark, atmospheric thriller with one of cinema's most shocking endings.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BOTUwODM5MTctZjczMi00OTk4LTg3NWUtNmVhMTAzNTNjYjcyXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Gone Girl", 
                "year": 2014, 
                "rating": 8.1, 
                "genre": "Thriller", 
                "description": "A man becomes the prime suspect in his wife's disappearance, but the truth is far more complicated than it appears. A twisting, darkly satirical look at marriage and media manipulation.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTk0MDQ3MzAzOV5BMl5BanBnXkFtZTgwNzU1NzE3MjE@._V1_.jpg"
            },
            {
                "title": "The Usual Suspects", 
                "year": 1995, 
                "rating": 8.5, 
                "genre": "Thriller", 
                "description": "A lone survivor of a deadly heist tells the story of how a group of criminals were brought together by a mysterious mastermind. A brilliant puzzle box of a film with an unforgettable twist.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BYTViNjMyNmUtNDFkNC00ZDRlLThmMDUtZDU2YWE4NGI2ZjVmXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Prisoners", 
                "year": 2013, 
                "rating": 8.1, 
                "genre": "Thriller", 
                "description": "When his daughter and her friend go missing, a desperate father takes matters into his own hands while a detective leads the official investigation. A tense, morally complex thriller.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTg0NTIzMjQ1NV5BMl5BanBnXkFtZTcwNDc3MzM5OQ@@._V1_.jpg"
            }
        ]
        
        # Create genres and movies
        self.stdout.write('Importing movies...')
        
        for movie_data in movies_data:
            genre, created = Genre.objects.get_or_create(name=movie_data["genre"])
            
            movie, created = Movie.objects.get_or_create(
                title=movie_data["title"],
                defaults={
                    "release_year": movie_data["year"],
                    "imdb_rating": movie_data["rating"],
                    "genre": genre,
                    "description": movie_data["description"],
                    "poster_url": movie_data.get("poster_url", ""),
                }
            )
            
            if created:
                self.stdout.write(f"  Added: {movie.title}")
            else:
                self.stdout.write(f"  Updated: {movie.title}")
        
        # Print summary
        genre_count = Genre.objects.count()
        movie_count = Movie.objects.count()
        self.stdout.write(self.style.SUCCESS(f'Successfully imported {genre_count} genres and {movie_count} movies'))