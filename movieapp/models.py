from django.db import models
from django.contrib.auth.models import User

class Industry(models.Model):
    name = models.CharField(max_length=50, unique=True)  # e.g., "Bollywood", "Hollywood"
    code = models.CharField(max_length=10, unique=True)  # e.g., "BOL", "HOL"
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = "Industries"

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    release_year = models.IntegerField()
    imdb_rating = models.FloatField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name='movies')
    industry = models.ForeignKey(Industry, on_delete=models.CASCADE, related_name='movies', null=True, blank=True)
    poster_url = models.URLField(max_length=500, blank=True)
    imdb_id = models.CharField(max_length=20, blank=True, null=True)
    # --- Add these two lines if they are missing ---
    video_file = models.FileField(upload_to='movies/', blank=True, null=True)
    has_video = models.BooleanField(default=False)
    # ------------------------------------------------
    
    class Meta:
        ordering = ['-imdb_rating']
    
    def __str__(self):
        return f"{self.title} ({self.release_year})"
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    favorite_genres = models.ManyToManyField(Genre, blank=True)
    preferred_industry = models.ForeignKey(Industry, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return self.user.username

# Signal to create user profile when user is created
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)