from django.contrib import admin
from .models import EventUserModel, CategoryModel, EventModel

# Register your models here.

admin.site.register(EventUserModel)
admin.site.register(CategoryModel)
admin.site.register(EventModel)
