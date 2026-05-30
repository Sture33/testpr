from django.contrib import admin

from .models import Question, TestMother

# Register your models here.
admin.site.register(TestMother)
admin.site.register(Question)
