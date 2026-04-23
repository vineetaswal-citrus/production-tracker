from django.db import models
from django.contrib.auth.models import User


class Project(models.Model):
    name = models.CharField(max_length=200)
    client = models.CharField(max_length=200)
    start_date = models.DateField()
    due_date = models.DateField()

    def __str__(self):
        return self.name


class Shot(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('wip', 'WIP'),
        ('review', 'Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    shot_code = models.CharField(max_length=100)
    artist = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    priority = models.IntegerField(default=1)
    due_date = models.DateField()
    notes = models.TextField(blank=True, null=True)
    upload = models.FileField(upload_to='uploads/', blank=True, null=True)

    def __str__(self):
        return self.shot_code


class Review(models.Model):
    shot = models.ForeignKey(Shot, on_delete=models.CASCADE)
    version = models.CharField(max_length=50)
    comment = models.TextField()
    approved = models.BooleanField(default=False)
    reviewer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)



class Profile(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('supervisor', 'Supervisor'),
        ('artist', 'Artist'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='artist')

    def __str__(self):
        return self.user.username


class Comment(models.Model):
    shot = models.ForeignKey(Shot, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
