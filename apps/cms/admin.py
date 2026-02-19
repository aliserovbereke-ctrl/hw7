from django.contrib import admin
from .models import MySkills

@admin.register(MySkills)
class MySkillsAdmin(admin.ModelAdmin):
    list_display = ('title', 'level')
