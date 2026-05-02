from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class EventUserModel(AbstractUser):
    full_name = models.CharField(max_length=100)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    user_type = models.CharField(max_length=10, choices=[('Admin', 'Admin'), ('Creator', 'Creator')])

    def __str__(self):
        return self.username

class CategoryModel(models.Model):
    category_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.category_name

class EventModel(models.Model):
    event_title = models.CharField(max_length=200)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    description = models.TextField()
    event_date = models.DateField()
    status = models.CharField(max_length=20, choices=[
        ('NotStarted', 'Not Started'),
        ('InProgress', 'In Progress'),
        ('Completed', 'Completed')
    ])
    created_by = models.ForeignKey(EventUserModel, on_delete=models.CASCADE)

    def __str__(self):
        return self.event_title
