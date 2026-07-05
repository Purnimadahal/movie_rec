from django.core.management.base import BaseCommand
from movieapp.models import Movie, Genre, Industry

class Command(BaseCommand):
    help = 'Import Bollywood and Hollywood movies into the database'
    
    def handle(self, *args, **kwargs):
        # Clear existing data
        self.stdout.write('Clearing existing data...')
        Movie.objects.all().delete()
        Genre.objects.all().delete()
        
        # Get or create industries
        bollywood, _ = Industry.objects.get_or_create(name="Bollywood", code="BOL")
        hollywood, _ = Industry.objects.get_or_create(name="Hollywood", code="HOL")
        
        self.stdout.write(f"Using industries: {bollywood.name}, {hollywood.name}")
        
        # Movie data organized by genre and industry
        movies_data = [
            # ========== BOLLYWOOD MOVIES ==========
            
            # Bollywood - Action (10 movies)
            {
                "title": "War", 
                "year": 2019, 
                "rating": 8.2, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "An Indian soldier chases an international terrorist who was once his mentor, leading to a high-stakes cat and mouse game across the globe with breathtaking action sequences.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNzU4ZjQ1MjktZDIxYy00ODliLTk4YmEtNDc4MWM3YzI1MjU4XkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_.jpg"
            },
            {
                "title": "Pathaan", 
                "year": 2023, 
                "rating": 8.1, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "An Indian spy battles a ruthless mercenary who plans to unleash a deadly biological weapon against India. A high-octane spy thriller with spectacular action set pieces.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjQyNGIyY2YtYzMwNC00NDViLWExYzgtYzM3YjA0Y2IxYzFmXkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_.jpg"
            },
            {
                "title": "Jawan", 
                "year": 2023, 
                "rating": 8.3, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "A man driven by a personal vendetta takes on a corrupt system, rallying common people to fight against injustice. A masala entertainer with social commentary.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZDM1MTU4YzgtMjIxZS00Y2NiLWI1ODMtZmU3NjQzMTQ3MjVlXkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_.jpg"
            },
            {
                "title": "Tiger Zinda Hai", 
                "year": 2017, 
                "rating": 7.8, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "Indian spy Tiger teams up with Pakistani agent Zoya to rescue nurses held hostage by a terrorist organization in Iraq. A high-octane action thriller with patriotic fervor.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTU1ODQ4NjQ2OV5BMl5BanBnXkFtZTgwMTY0NDEyMzI@._V1_.jpg"
            },
            {
                "title": "Bang Bang", 
                "year": 2014, 
                "rating": 7.2, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "A bank receptionist gets caught up in the adventure of a man on the run who may or may not be a terrorist. A stylish action entertainer with international locations.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTk4NjE3ODk4Nl5BMl5BanBnXkFtZTgwNjc1NDM3MjE@._V1_.jpg"
            },
            {
                "title": "Dhoom 3", 
                "year": 2013, 
                "rating": 7.5, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "A Chicago banker uses his circus skills to rob the bank that foreclosed on his family's circus, attracting the attention of a determined cop. A thrilling action spectacle.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BODU5ZjFlMTMtYzcyMS00YzJhLWE5NTctNzQ4NWQ5ZTVjZTU5XkEyXkFqcGdeQXVyNDUzOTQ5MjY@._V1_.jpg"
            },
            {
                "title": "Singham", 
                "year": 2011, 
                "rating": 7.7, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "An honest cop takes on a powerful politician who terrorizes the city. A mass action entertainer that defined the 'mass' cop genre in Bollywood.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTU5NTYyNzA5MV5BMl5BanBnXkFtZTcwMjA1Nzc3Ng@@._V1_.jpg"
            },
            {
                "title": "Don", 
                "year": 2006, 
                "rating": 7.9, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "A lookalike of a notorious gangster is recruited by the police to infiltrate the criminal underworld, but things go awry. A stylish remake with memorable performances.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTQxNzU2NTc5M15BMl5BanBnXkFtZTcwNzE2MTYzMQ@@._V1_.jpg"
            },
            {
                "title": "Ghajini", 
                "year": 2008, 
                "rating": 7.8, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "A man with short-term memory loss searches for his girlfriend's killers, using notes and tattoos to remember his mission. A powerful action drama with emotional depth.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTA1YzQzMTMtZTAxMC00YzFhLTg0MTYtYzBjZWNkZjQ4MjI2XkEyXkFqcGdeQXVyNDUzOTQ5MjY@._V1_.jpg"
            },
            {
                "title": "Baaghi", 
                "year": 2016, 
                "rating": 6.9, 
                "genre": "Action", 
                "industry": bollywood,
                "description": "A martial arts student fights to rescue his girlfriend from a powerful criminal. A high-energy action film showcasing impressive fight choreography.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTg2MjA3NDk2N15BMl5BanBnXkFtZTgwODI5NTY3ODE@._V1_.jpg"
            },
            
            # Bollywood - Comedy (10 movies)
            {
                "title": "3 Idiots", 
                "year": 2009, 
                "rating": 8.4, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "Two friends search for their long-lost college buddy, reminiscing about their engineering college days where they challenged the education system and discovered the true meaning of success.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNTkyOGVjMGEtNmQzZi00NzFlLTlhOWQtODYyMDc2ZGJmYzFhXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "PK", 
                "year": 2014, 
                "rating": 8.1, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "An alien arrives on Earth and questions the religious beliefs and superstitions he encounters, leading to a journey of self-discovery and social commentary that challenges blind faith.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTYzOTE2NjkxN15BMl5BanBnXkFtZTgwMDgzMTg0MzE@._V1_.jpg"
            },
            {
                "title": "Munna Bhai M.B.B.S.", 
                "year": 2003, 
                "rating": 8.2, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "A lovable gangster enrolls in medical school to fulfill his father's dream, using his unique 'bhai' methods to heal patients and teach real medicine. A heartwarming comedy with a message.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMzQ4MTBlYTQtMzJkYS00OGFjLTljZjQtMTg2YTBkNmI1MjQ5XkEyXkFqcGdeQXVyMTMxMTY0OTQ@._V1_.jpg"
            },
            {
                "title": "Lage Raho Munna Bhai", 
                "year": 2006, 
                "rating": 8.2, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "Munna Bhai accidentally becomes a radio host and starts promoting Gandhian philosophy, leading to hilarious situations and touching lives. A perfect blend of comedy and social relevance.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNWJlYmI0Y2MtYzY3ZS00YzM3LWI5YTUtMTUzMjYwNTM5Y2E5XkEyXkFqcGdeQXVyNDUzOTQ5MjY@._V1_.jpg"
            },
            {
                "title": "Hera Pheri", 
                "year": 2000, 
                "rating": 8.3, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "Three unemployed men get caught in a web of confusion, chaos, and comedy when a ransom call leads them on a wild chase. A cult classic comedy with unforgettable performances.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNDA3YWUwNjAtNDI3OS00YmNlLTg5MTMtNzA3ODI5N2IxZjUyXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_.jpg"
            },
            {
                "title": "Andaz Apna Apna", 
                "year": 1994, 
                "rating": 8.3, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "Two slackers compete for the affection of a wealthy girl, unaware that her lookalike and a gang of criminals are also part of the chaotic comedy. A legendary cult comedy.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNzYxNWJjOTMtZTRhMi00ZTNhLWFjYjQtZjU1MjE4ZWIzYzMyXkEyXkFqcGdeQXVyODk1MzE5NDA@._V1_.jpg"
            },
            {
                "title": "Golmaal: Fun Unlimited", 
                "year": 2006, 
                "rating": 7.7, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "Four con artists pretend to be blind to rent a house from a strict homeowner, leading to a series of hilarious misunderstandings and situations.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTk2MjEwOTc1M15BMl5BanBnXkFtZTcwMjA2MzI1MQ@@._V1_.jpg"
            },
            {
                "title": "Chup Chup Ke", 
                "year": 2006, 
                "rating": 7.6, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "A man drowning in debt fakes his death and returns disguised as a deaf-mute, getting entangled in a rich family's problems. A laugh riot with memorable characters.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZmI1YWIwMzYtYzVkMi00MDU4LThhMTgtN2QxMTVjNTQ0YzMwXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_.jpg"
            },
            {
                "title": "Bhool Bhulaiyaa", 
                "year": 2007, 
                "rating": 7.9, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "A psychiatrist investigates a haunted palace where a dancer's ghost is said to roam, uncovering family secrets and psychological truths. A comedy-horror blend with iconic music.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjE1MjA3Mzc2Nl5BMl5BanBnXkFtZTcwMTI2MzQ0MQ@@._V1_.jpg"
            },
            {
                "title": "Stree", 
                "year": 2018, 
                "rating": 8.0, 
                "genre": "Comedy", 
                "industry": bollywood,
                "description": "In a small town haunted by a female spirit who abducts men at night, a group of friends must uncover the mystery while dealing with their own romantic entanglements. A horror-comedy gem.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjk4NGZiMzAtODllOC00MzU5LWEwZGMtNjZjYzFhZjY3YjM5XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_.jpg"
            },
            
            # Bollywood - Drama (10 movies)
            {
                "title": "Dangal", 
                "year": 2016, 
                "rating": 8.4, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "A former wrestler trains his daughters to become world-class wrestlers, defying societal norms and inspiring a nation. Based on the true story of Mahavir Singh Phogat and his daughters.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTQ4MzQzMzM2Nl5BMl5BanBnXkFtZTgwMTQ1NzU3MDI@._V1_.jpg"
            },
            {
                "title": "Taare Zameen Par", 
                "year": 2007, 
                "rating": 8.4, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "An art teacher discovers that a struggling young boy has dyslexia and helps him overcome his learning disability through creative methods. A heartwarming story about understanding and compassion.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMDhjZWViN2MtNzgxOS00NmI4LThiZDQtZWI3MDc4YzAyMzFmXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_.jpg"
            },
            {
                "title": "Bajrangi Bhaijaan", 
                "year": 2015, 
                "rating": 8.0, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "A devoted man embarks on a journey to reunite a mute Pakistani girl with her family, crossing borders and overcoming political tensions with nothing but his faith and determination.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjE1NjQ5ODc2NV5BMl5BanBnXkFtZTgwOTM5ODIxNjE@._V1_.jpg"
            },
            {
                "title": "Gully Boy", 
                "year": 2019, 
                "rating": 8.0, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "A young man from the slums of Mumbai rises to become a renowned rapper, using his lyrics to express the struggles and aspirations of his community. Inspired by the lives of Indian street rappers.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZDkzMTQ1YTMtMDE5NC00N2Q1LWI4MTEtNTYzNGI1NTViNWI1XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_.jpg"
            },
            {
                "title": "Swades", 
                "year": 2004, 
                "rating": 8.3, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "A successful NASA scientist returns to India to bring his nanny back to America, but instead finds himself reconnecting with his roots and working to bring electricity to a rural village.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BYzExOTcwNjYtZTljMC00YTQ2LWI2YjYtNWFlYzQ0YTJhNzJmXkEyXkFqcGdeQXVyNjQ2MjQ5NzM@._V1_.jpg"
            },
            {
                "title": "Black", 
                "year": 2005, 
                "rating": 8.2, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "The story of a deaf-blind girl and her relationship with her teacher who helps her connect with the world despite her disabilities. A powerful and emotional journey of determination.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZTgxZjc1ZDQtNzE4Ny00MjMwLThlYzQtOGQ1ZTA4Y2RhYzA3XkEyXkFqcGdeQXVyNDUzOTQ5MjY@._V1_.jpg"
            },
            {
                "title": "Rang De Basanti", 
                "year": 2006, 
                "rating": 8.2, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "A British filmmaker casts a group of young Indian actors in a documentary about freedom fighters, leading them to draw parallels between past and present and sparking a revolution.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTUxNTQ3NjM5MV5BMl5BanBnXkFtZTcwOTg4NjQ3MQ@@._V1_.jpg"
            },
            {
                "title": "Udaan", 
                "year": 2010, 
                "rating": 8.2, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "After being expelled from boarding school, a teenager returns to his authoritarian father's home, where he must fight for his dream of becoming a writer against all odds.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNDMwMDcyMDktNDI5MC00YmNkLThhYzUtY2Q5YjUyMTQ5MjNlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Queen", 
                "year": 2014, 
                "rating": 8.1, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "A Delhi girl abandoned by her fiancé just before her wedding decides to go on her honeymoon alone, discovering herself and the world in ways she never imagined.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNWYyOWRlOWItZWM5MS00ZjJkLWI0MTUtYTE3NTI5MDAwYjgyXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_.jpg"
            },
            {
                "title": "Article 15", 
                "year": 2019, 
                "rating": 8.1, 
                "genre": "Drama", 
                "industry": bollywood,
                "description": "A young IPS officer arrives in a rural village and investigates the disappearance of three girls, uncovering deep-rooted caste discrimination and systemic injustice.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZTYwYzY1OTEtM2I2OC00ZWRmLWIyMWItYjM1OTAxYjI0YjQzXkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_.jpg"
            },
            
            # Bollywood - Romance (8 movies)
            {
                "title": "Dilwale Dulhania Le Jayenge", 
                "year": 1995, 
                "rating": 8.1, 
                "genre": "Romance", 
                "industry": bollywood,
                "description": "A young man and woman fall in love during a European vacation, but must convince her traditional father to accept their relationship. The longest-running film in Indian cinema history.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMDQ2ZmE2NTMtZDE2Zi00Y2U5LTk1NDItOW81YTk0YzM5MWM3XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_.jpg"
            },
            {
                "title": "Jab We Met", 
                "year": 2007, 
                "rating": 8.0, 
                "genre": "Romance", 
                "industry": bollywood,
                "description": "A depressed businessman meets a vivacious chatterbox on a train, and their journey together changes both their lives forever. A charming romantic comedy with memorable performances.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTMyOTk4MjY4Nl5BMl5BanBnXkFtZTcwODUyNTA4Mg@@._V1_.jpg"
            },
            {
                "title": "Yeh Jawaani Hai Deewani", 
                "year": 2013, 
                "rating": 7.7, 
                "genre": "Romance", 
                "industry": bollywood,
                "description": "Two diametrically opposite individuals meet at a trekking trip and again at a wedding years later, exploring love, friendship, and the conflict between dreams and relationships.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BODA4MjMxODA3Ml5BMl5BanBnXkFtZTgwNTU2NzIxNzE@._V1_.jpg"
            },
            {
                "title": "Barfi!", 
                "year": 2012, 
                "rating": 8.1, 
                "genre": "Romance", 
                "industry": bollywood,
                "description": "The story of a deaf-mute young man and his relationships with two very different women, told through a series of flashbacks and spanning several decades.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTQzMTEyODY2M15BMl5BanBnXkFtZTcwMjQ5MzU2OA@@._V1_.jpg"
            },
            {
                "title": "Ae Dil Hai Mushkil", 
                "year": 2016, 
                "rating": 7.2, 
                "genre": "Romance", 
                "industry": bollywood,
                "description": "Ayan falls in love with his best friend Alizeh, but she only sees him as a friend. Their relationship evolves over the years as they navigate love, friendship, and heartbreak.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZGI5MjBmYzYtMzJhZi00NGI1LTk3NjItZDY0ZWRlMjQxYzY1XkEyXkFqcGdeQXVyNTA4NzY1MzY@._V1_.jpg"
            },
            {
                "title": "Rockstar", 
                "year": 2011, 
                "rating": 7.7, 
                "genre": "Romance", 
                "industry": bollywood,
                "description": "A college student's life is transformed when he falls in love with a girl from a different background, channeling his emotions into music that makes him a rockstar.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTc4NjQ4MzU4Nl5BMl5BanBnXkFtZTcwNjY2NTQ5Ng@@._V1_.jpg"
            },
            {
                "title": "Love Aaj Kal", 
                "year": 2009, 
                "rating": 7.6, 
                "genre": "Romance", 
                "industry": bollywood,
                "description": "Two parallel love stories set in different eras explore how love and relationships have evolved over time, yet remain fundamentally the same.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZjY4YjBjZjQtYzRlNy00MTEzLWI5YzgtYjkwYzE3NjcxYmVhXkEyXkFqcGdeQXVyNjQ2MjQ5NzM@._V1_.jpg"
            },
            {
                "title": "Tamasha", 
                "year": 2015, 
                "rating": 7.8, 
                "genre": "Romance", 
                "industry": bollywood,
                "description": "A man trapped in a monotonous corporate job rediscovers his true passionate self through a chance encounter with a woman who reminds him of who he used to be.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTQwMjM3MTU4Ml5BMl5BanBnXkFtZTgwMzkwMzAwNjE@._V1_.jpg"
            },
            
            # Bollywood - Thriller (7 movies)
            {
                "title": "Drishyam", 
                "year": 2015, 
                "rating": 8.2, 
                "genre": "Thriller", 
                "industry": bollywood,
                "description": "A man goes to extreme lengths to protect his family from a powerful cop after they accidentally become involved in a crime. A gripping cat-and-mouse thriller.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BYmJhZmJlYTItZmZlNy06ZTk0LWI0ZWYtYjQ1MmJlODYzYjk2XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_.jpg"
            },
            {
                "title": "Andhadhun", 
                "year": 2018, 
                "rating": 8.3, 
                "genre": "Thriller", 
                "industry": bollywood,
                "description": "A blind pianist witnesses a murder and gets entangled in a web of lies, deception, and murder where nothing is what it seems. A darkly comic thriller with twists galore.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZWZhMjhhZmYtOTAxOC00NDhhLTgxMzktZjM5ZTVlM2E5MWIyXkEyXkFqcGdeQXVyNDY5MTUyNjU@._V1_.jpg"
            },
            {
                "title": "Kahaani", 
                "year": 2012, 
                "rating": 8.2, 
                "genre": "Thriller", 
                "industry": bollywood,
                "description": "A pregnant woman arrives in Kolkata searching for her missing husband during the Durga Puja festival, uncovering a conspiracy that challenges everything she knows.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTQ1NDI0NzkyOF5BMl5BanBnXkFtZTcwNzAyNzE2Nw@@._V1_.jpg"
            },
            {
                "title": "Talaash", 
                "year": 2012, 
                "rating": 7.8, 
                "genre": "Thriller", 
                "industry": bollywood,
                "description": "A police officer investigating a mysterious car accident discovers supernatural elements intertwined with the case, while dealing with personal tragedy in his own life.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTQ1OTQ1ODg0OF5BMl5BanBnXkFtZTcwNTc2NDI2OA@@._V1_.jpg"
            },
            {
                "title": "Special 26", 
                "year": 2013, 
                "rating": 8.0, 
                "genre": "Thriller", 
                "industry": bollywood,
                "description": "A group of con artists posing as government officials conduct daring daytime heists, while a determined cop tries to catch them. Based on true events.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTQ1NDI5MjMzNF5BMl5BanBnXkFtZTcwMTc0MDQwOQ@@._V1_.jpg"
            },
            {
                "title": "A Wednesday", 
                "year": 2008, 
                "rating": 8.2, 
                "genre": "Thriller", 
                "industry": bollywood,
                "description": "A common man calls the Mumbai police commissioner, threatening to detonate bombs across the city unless four terrorists are released. A taut thriller that questions justice and terrorism.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BOTcwMzdiMWItMjZlOS00MzAzLTg5OTItNTA4OGYyMjBhMmRiXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_.jpg"
            },
            {
                "title": "Raat Akeli Hai", 
                "year": 2020, 
                "rating": 7.8, 
                "genre": "Thriller", 
                "industry": bollywood,
                "description": "A small-town cop investigates the murder of a wealthy patriarch, uncovering dark family secrets and forbidden relationships in a house full of suspects.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZDEwYzU4YzMtZjU5Yy00MmU3LWI3ZmItNWQwYTU4ZDA1MzE5XkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_.jpg"
            },
            
            # ========== HOLLYWOOD MOVIES ==========
            
            # Hollywood - Action (10 movies)
            {
                "title": "The Dark Knight", 
                "year": 2008, 
                "rating": 9.0, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "Batman faces his greatest challenge yet when the Joker, a chaotic criminal mastermind, plunges Gotham City into anarchy. This groundbreaking superhero film explores themes of chaos and morality.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTMxNTMwODM0NF5BMl5BanBnXkFtZTcwODAyMTk2Mw@@._V1_.jpg"
            },
            {
                "title": "Inception", 
                "year": 2010, 
                "rating": 8.8, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "A skilled thief who enters people's dreams to steal their secrets is offered a chance to have his criminal record erased if he can successfully plant an idea in someone's mind.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_.jpg"
            },
            {
                "title": "The Matrix", 
                "year": 1999, 
                "rating": 8.7, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "A computer hacker learns that reality as he knows it is a simulation created by intelligent machines, and joins a rebellion to free humanity from their control.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNzQzOTk3OTAtNDQ0Zi00ZTVkLWI0MTEtMDllZjNkYzNjNTc4L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Gladiator", 
                "year": 2000, 
                "rating": 8.5, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "A betrayed Roman general seeks revenge against the corrupt emperor who murdered his family and sent him into slavery. This epic historical drama combines breathtaking action with a powerful story.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMDliMmNhNDEtODUyOS00MjNlLTgxODEtN2U3NzIxMGVkZTA1L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Mad Max: Fury Road", 
                "year": 2015, 
                "rating": 8.1, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "In a post-apocalyptic wasteland, a drifter joins forces with a rebel warrior to escape a tyrannical warlord and his army. A non-stop adrenaline rush with spectacular practical stunts.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BN2EwM2I5OWMtMGQyMi00Zjg1LWJkNTctZTdjYTA4OGUwZjMyXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_.jpg"
            },
            {
                "title": "John Wick", 
                "year": 2014, 
                "rating": 7.4, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "A retired hitman is forced back into the criminal underworld when a group of thugs steals his car and kills his dog—the last gift from his late wife. A stylish, kinetic action film.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTU2NjA1ODgzMF5BMl5BanBnXkFtZTgwMTM2MTI4MjE@._V1_.jpg"
            },
            {
                "title": "Die Hard", 
                "year": 1988, 
                "rating": 8.2, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "A New York cop finds himself in a Los Angeles skyscraper when terrorists take it over during a Christmas party. He must single-handedly save the hostages and stop the criminals.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZjRlNDUxZjAtOGQ4OC00OTNlLTgxNmQtYTBmMDgwZmNmNjkxXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_.jpg"
            },
            {
                "title": "Terminator 2", 
                "year": 1991, 
                "rating": 8.5, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "A cyborg assassin is sent back in time to protect a young John Connor from a more advanced, shape-shifting model. A landmark film in visual effects and action choreography.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMGU2NzRmZjUtOGUxYS00ZjdjLWEwZWItY2NlM2JhNjkxNTFmXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "The Raid", 
                "year": 2011, 
                "rating": 7.6, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "A SWAT team becomes trapped in a tenement run by a ruthless mobster and must fight for their lives. Features some of the most intense martial arts action ever filmed.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTk5MzU2NzY1Nl5BMl5BanBnXkFtZTcwNjY3NDc0Nw@@._V1_.jpg"
            },
            {
                "title": "Mission: Impossible - Fallout", 
                "year": 2018, 
                "rating": 7.7, 
                "genre": "Action", 
                "industry": hollywood,
                "description": "Ethan Hunt and his IMF team race against time to prevent a global catastrophe after a mission goes wrong. Features breathtaking practical stunts, including Tom Cruise actually flying a helicopter.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNjRlZmM0ODktY2RjNS00ZDdjLWJhZGYtNDljNWZkMGM5YTg3XkEyXkFqcGdeQXVyNjAwMjI5MDk@._V1_.jpg"
            },
            
            # Hollywood - Comedy (8 movies)
            {
                "title": "The Intouchables", 
                "year": 2011, 
                "rating": 8.5, 
                "genre": "Comedy", 
                "industry": hollywood,
                "description": "A wealthy quadriplegic hires a young man from the projects as his caregiver, and they form an unlikely friendship that transcends class and race. A heartwarming true story.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTYxNDA3MDQwNl5BMl5BanBnXkFtZTcwNTU4Mzc1Nw@@._V1_.jpg"
            },
            {
                "title": "Life is Beautiful", 
                "year": 1997, 
                "rating": 8.6, 
                "genre": "Comedy", 
                "industry": hollywood,
                "description": "A Jewish man uses his imagination to convince his young son that their time in a concentration camp is actually an elaborate game, with the prize being a real tank.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BYmJmM2Q4NmMtYThmNC00ZjRlLThjNDAtODg1ZDQwMzI1YjgyXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_.jpg"
            },
            {
                "title": "The Grand Budapest Hotel", 
                "year": 2014, 
                "rating": 8.1, 
                "genre": "Comedy", 
                "industry": hollywood,
                "description": "A legendary concierge at a famous European hotel is framed for murder, leading to a madcap adventure involving a stolen painting, a family feud, and a prison break.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMzM5NjUxOTEyMl5BMl5BanBnXkFtZTgwNjEyMDM0MDE@._V1_.jpg"
            },
            {
                "title": "Superbad", 
                "year": 2007, 
                "rating": 7.6, 
                "genre": "Comedy", 
                "industry": hollywood,
                "description": "Two high school seniors navigate one crazy night of partying, trying to buy alcohol for a party in the hopes of impressing their crushes before graduation.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTc0NjIyMjA2OF5BMl5BanBnXkFtZTcwMzIxNDE1MQ@@._V1_.jpg"
            },
            {
                "title": "The Hangover", 
                "year": 2009, 
                "rating": 7.7, 
                "genre": "Comedy", 
                "industry": hollywood,
                "description": "Three friends wake up after a bachelor party in Las Vegas with no memory of the night before and the groom missing. They must retrace their steps to find him before the wedding.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNGQwZjg5YmYtY2VkNC00NzliLTljYTctNzI5NmU3MjE2ODQzXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_.jpg"
            },
            {
                "title": "Groundhog Day", 
                "year": 1993, 
                "rating": 8.0, 
                "genre": "Comedy", 
                "industry": hollywood,
                "description": "A cynical TV weatherman finds himself reliving the same day over and over again. He uses his predicament to better himself and win the heart of his producer.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZWIxNzM5YzQtY2FmMS00Yjc3LWI1ZjUtNGVjMjMzZTIxZTIxXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Monty Python and the Holy Grail", 
                "year": 1975, 
                "rating": 8.2, 
                "genre": "Comedy", 
                "industry": hollywood,
                "description": "King Arthur and his knights embark on a quest for the Holy Grail, encountering absurd obstacles including killer rabbits, taunting Frenchmen, and the Knights Who Say Ni.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BN2IyNTE4YzUtZWU0Mi00MGIwLTgyMmQtMzQ4YzQxYWNlYWE2XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Bridesmaids", 
                "year": 2011, 
                "rating": 6.8, 
                "genre": "Comedy", 
                "industry": hollywood,
                "description": "A woman's life falls apart as she competes with a perfect bridesmaid for the affections of her best friend. A hilarious and poignant look at female friendship.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMjAyOTMyMzUxNl5BMl5BanBnXkFtZTcwODI4MzE0NA@@._V1_.jpg"
            },
            
            # Hollywood - Drama (10 movies)
            {
                "title": "The Shawshank Redemption", 
                "year": 1994, 
                "rating": 9.3, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "Andy Dufresne, a successful banker, is wrongly convicted of murder and sent to Shawshank Prison. Over two decades, he finds hope and friendship in the face of brutal conditions.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNDE3ODcxYzMtY2YzZC00NmNlLWJiNDMtZDViZWM2MzIxZDYwXkEyXkFqcGdeQXVyNjAwNDUxODI@._V1_.jpg"
            },
            {
                "title": "The Godfather", 
                "year": 1972, 
                "rating": 9.2, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "The aging patriarch of an organized crime dynasty transfers control of his empire to his reluctant son. An epic story of family, power, and betrayal.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BM2MyNjYxNmUtYTAwNi00MTYxLWJmNWYtYzZlODY3ZTk3OTFlXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_.jpg"
            },
            {
                "title": "Schindler's List", 
                "year": 1993, 
                "rating": 9.0, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "Oskar Schindler, a German businessman, starts a factory to employ Jewish workers during World War II. As the Holocaust unfolds, Schindler's perspective shifts from profit to humanity.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNDE4OTMxMTctNmRhYy00NWE2LTg3YzItYTk3M2UwOTU5Njg4XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Forrest Gump", 
                "year": 1994, 
                "rating": 8.8, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "Forrest Gump, a man with a low IQ, accidentally influences several key historical events in the 20th century while searching for his childhood sweetheart.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNWIwODRlZTUtY2U3ZS00Yzg1LWJhNzYtMmZiYmEyNmU1NjMzXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_.jpg"
            },
            {
                "title": "Fight Club", 
                "year": 1999, 
                "rating": 8.8, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "An insomniac office worker and a devilish soap maker form an underground fight club that evolves into something much more. A darkly satirical examination of modern masculinity.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNDIzNDU0YzEtYzE5Ni00ZjdkLTk1NjQtY2M3ZjQ1MTI3NDQxXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Goodfellas", 
                "year": 1990, 
                "rating": 8.7, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "The story of Henry Hill and his life in the mob, covering his relationship with his partners and the police. A gritty, unflinching look at the rise and fall of a gangster.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BY2NkZjEzMDgtN2RjYy00YzM1LWI4ZmQtMjIwYjFjNmI3ZGEwXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_.jpg"
            },
            {
                "title": "The Green Mile", 
                "year": 1999, 
                "rating": 8.6, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "A death row corrections officer discovers that one of his inmates possesses a mysterious healing power. A powerful exploration of compassion, justice, and the human spirit.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTUxMzQyNjA5MF5BMl5BanBnXkFtZTYwOTU2NTY3._V1_.jpg"
            },
            {
                "title": "The Pianist", 
                "year": 2002, 
                "rating": 8.5, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "A Polish Jewish musician struggles to survive the destruction of the Warsaw ghetto during World War II. Based on the true story of Władysław Szpilman.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BOWRiZDIxZjktMTA1NC00MDQ2LWEzMjUtMTE3NjFjMGU0NTZkXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "American Beauty", 
                "year": 1999, 
                "rating": 8.3, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "A middle-aged father, tired of his mundane life, develops an obsession with his daughter's best friend. This darkly comedic drama explores the search for beauty and meaning.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BM2MxYzE4YzMtNTQ5MS00MjU2LWJlNmQtMjIwYzE3YzE2MjQ5XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "The Social Network", 
                "year": 2010, 
                "rating": 7.7, 
                "genre": "Drama", 
                "industry": hollywood,
                "description": "Harvard student Mark Zuckerberg creates Facebook and becomes the youngest billionaire, but finds himself entangled in legal battles with those who claim he stole their idea.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BOGUyZDUxZjEtMmIzMC00MzlmLTg4MGItZWJmMzBhZjE0Mjc1XkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_.jpg"
            },
            
            # Hollywood - Thriller (6 movies)
            {
                "title": "Se7en", 
                "year": 1995, 
                "rating": 8.6, 
                "genre": "Thriller", 
                "industry": hollywood,
                "description": "Two detectives hunt a serial killer who uses the seven deadly sins as his motives. A dark, atmospheric thriller with one of cinema's most shocking endings.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BOTUwODM5MTctZjczMi00OTk4LTg3NWUtNmVhMTAzNTNjYjcyXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Gone Girl", 
                "year": 2014, 
                "rating": 8.1, 
                "genre": "Thriller", 
                "industry": hollywood,
                "description": "A man becomes the prime suspect in his wife's disappearance, but the truth is far more complicated than it appears. A twisting, darkly satirical look at marriage and media.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTk0MDQ3MzAzOV5BMl5BanBnXkFtZTgwNzU1NzE3MjE@._V1_.jpg"
            },
            {
                "title": "The Usual Suspects", 
                "year": 1995, 
                "rating": 8.5, 
                "genre": "Thriller", 
                "industry": hollywood,
                "description": "A lone survivor of a deadly heist tells the story of how a group of criminals were brought together by a mysterious mastermind. A brilliant puzzle box with an unforgettable twist.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BYTViNjMyNmUtNDFkNC00ZDRlLThmMDUtZDU2YWE4NGI2ZjVmXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "Prisoners", 
                "year": 2013, 
                "rating": 8.1, 
                "genre": "Thriller", 
                "industry": hollywood,
                "description": "When his daughter and her friend go missing, a desperate father takes matters into his own hands while a detective leads the official investigation. A tense, morally complex thriller.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BMTg0NTIzMjQ1NV5BMl5BanBnXkFtZTcwNDc3MzM5OQ@@._V1_.jpg"
            },
            {
                "title": "The Silence of the Lambs", 
                "year": 1991, 
                "rating": 8.6, 
                "genre": "Thriller", 
                "industry": hollywood,
                "description": "A young FBI trainee seeks the help of an imprisoned cannibalistic serial killer to catch another killer who skins his victims. A psychological thriller masterpiece.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BNjNhZTk0ZmEtNjJhMi00YzFlLWE1MmEtYzM1M2ZmMGMwMTU4XkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_.jpg"
            },
            {
                "title": "The Shining", 
                "year": 1980, 
                "rating": 8.4, 
                "genre": "Thriller", 
                "industry": hollywood,
                "description": "A family heads to an isolated hotel for the winter where a mysterious presence influences the father into violence. Stanley Kubrick's masterpiece of psychological horror.",
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZWFlYmY2MGEtZjVkYS00YzU4LTg0YjQtYzY1ZGE3NTA5NGQxXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_.jpg"
            }
        ]
        
        # Create genres and movies
        self.stdout.write('Importing movies...')
        
        # Track genres created
        genres_created = set()
        
        for movie_data in movies_data:
            # Get or create genre
            genre, created = Genre.objects.get_or_create(name=movie_data["genre"])
            if created:
                genres_created.add(genre.name)
            
            # Create movie
            movie, created = Movie.objects.get_or_create(
                title=movie_data["title"],
                defaults={
                    "release_year": movie_data["year"],
                    "imdb_rating": movie_data["rating"],
                    "genre": genre,
                    "industry": movie_data["industry"],
                    "description": movie_data["description"],
                    "poster_url": movie_data.get("poster_url", ""),
                }
            )
            
            if created:
                self.stdout.write(f"  Added: {movie.title} ({movie.industry.name})")
            else:
                self.stdout.write(f"  Updated: {movie.title}")
        
        # Print summary
        genre_count = Genre.objects.count()
        movie_count = Movie.objects.count()
        bollywood_count = Movie.objects.filter(industry__name="Bollywood").count()
        hollywood_count = Movie.objects.filter(industry__name="Hollywood").count()
        
        self.stdout.write(self.style.SUCCESS(f'Successfully imported {genre_count} genres'))
        self.stdout.write(self.style.SUCCESS(f'Total movies: {movie_count}'))
        self.stdout.write(self.style.SUCCESS(f'  Bollywood: {bollywood_count} movies'))
        self.stdout.write(self.style.SUCCESS(f'  Hollywood: {hollywood_count} movies'))