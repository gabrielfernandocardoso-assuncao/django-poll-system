from django.contrib import admin
from .models import Choice, Question, Vote

# Register your models here.
admin.site.register(Vote)
admin.site.register(Choice)
admin.site.register(Question)