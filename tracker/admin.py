from django.contrib import admin
from .models import Project, Shot, Review, Profile, Comment, Notification

admin.site.register(Project)
admin.site.register(Shot)
admin.site.register(Review)
admin.site.register(Profile)
admin.site.register(Comment)
admin.site.register(Notification)