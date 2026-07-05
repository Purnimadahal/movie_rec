class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    release_year = models.IntegerField()
    imdb_rating = models.FloatField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name='movies')
    industry = models.ForeignKey(Industry, on_delete=models.CASCADE, related_name='movies', null=True, blank=True)
    poster_url = models.URLField(max_length=500, blank=True)
    imdb_id = models.CharField(max_length=20, blank=True, null=True)
    # Add these two new fields
    video_file = models.FileField(upload_to='movies/', blank=True, null=True)
    has_video = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-imdb_rating']
    
    def __str__(self):
        return f"{self.title} ({self.release_year}) - {self.industry if self.industry else 'Unknown'} - IMDb: {self.imdb_rating}"