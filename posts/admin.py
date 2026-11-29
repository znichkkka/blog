from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at',)
    list_filter = ('created_at',)
    fields = ('title', 'description', 'content',)
    search_fields = ('title',)
    ordering = ('-created_at',)

    list_per_page =  10
