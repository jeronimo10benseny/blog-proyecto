from django.contrib import admin

from .models import Entry, Post, Profile, Topic


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "created_at",
        "updated_at",
    )
    search_fields = (
        "title",
        "content",
        "author__username",
    )
    list_filter = (
        "created_at",
        "updated_at",
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "website",
    )
    search_fields = (
        "user__username",
        "user__email",
        "biography",
    )


admin.site.register(Topic)
admin.site.register(Entry)