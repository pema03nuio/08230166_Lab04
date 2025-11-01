from django.contrib import admin

# Register your models here.
from .models import LearningJourney, AboutMe

@admin.register(LearningJourney)
class LearningJourneyAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_created')
    search_fields = ('title',)

@admin.register(AboutMe)
class AboutMeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')
