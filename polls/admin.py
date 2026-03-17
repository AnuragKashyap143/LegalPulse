from django.contrib import admin
from .models import PollVote, PollComment


@admin.register(PollVote)
class PollVoteAdmin(admin.ModelAdmin):
    list_display = ['ip_address', 'vote', 'created_at']
    list_filter = ['vote']


@admin.register(PollComment)
class PollCommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'ip_address', 'comment', 'created_at']
    search_fields = ['user__username', 'comment']
