from django.db import models

# Create your models here.
# Model for Learning Journey content
class LearningJourney(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    date_created = models.DateField("Date", blank=True, null=True)

    def __str__(self):
        return self.title


# Model for About Me information
class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    short_intro = models.CharField(max_length=255)
    description = models.TextField()
    hobbies = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name
