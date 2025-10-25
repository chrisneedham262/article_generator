from django.contrib import admin
from .models import Article

# Register your models here.

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'word_count', 'source_file', 'created_at')
    list_filter = ('created_at', 'source_file')
    search_fields = ('title', 'content')
    readonly_fields = ('created_at',)
