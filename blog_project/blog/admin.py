from django.contrib import admin
from .models import Category, Post, Tag, UserProfile, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'status', 'created_at']
    list_filter = ['status', 'category', 'created_at']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']  # Nice interface for ManyToMany

    def save_model(self, request, obj, form, change):
        """
        Automatically set the author to the current user if not set
        """
        if not obj.author_id:
            obj.author = request.user
        super().save_model(request, obj, form, change)


admin.site.register(Tag)
admin.site.register(UserProfile)
admin.site.register(Comment)

