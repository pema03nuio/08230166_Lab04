from django.shortcuts import render

# Create your views here.
from datetime import datetime
from .models import LearningJourney, AboutMe

def index(request):
    # Fetch all journey entries
    journeys = LearningJourney.objects.all().order_by('-date_created')
    return render(request, 'index.html', {
        'journeys': journeys,
        'current_year': datetime.now().year
    })


def aboutMe(request):
    # Fetch About Me data (take the first one if exists)
    about = AboutMe.objects.first()
    return render(request, 'aboutMe.html', {
        'about': about,
        'current_year': datetime.now().year
    })
