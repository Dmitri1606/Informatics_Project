from django.contrib import admin
from .models import ForumTopic, Comment

admin.site.register(ForumTopic)
admin.site.register(Comment)