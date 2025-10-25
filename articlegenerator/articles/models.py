from django.db import models
from django.utils import timezone

# Create your models here.

class Article(models.Model):
    """
    Model to store generated articles
    """
    title = models.CharField(max_length=500)
    content = models.TextField()
    word_count = models.IntegerField()
    source_file = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} ({self.word_count} words)"
