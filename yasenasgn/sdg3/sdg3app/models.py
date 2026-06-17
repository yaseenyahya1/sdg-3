from django.db import models

class HealthRegistration(models.Model):

    INTEREST_CHOICES = [
    ('mental_health','Mental Health Awareness'),
    ('disease_prevention','Disease Prevention'),
    ('nutrition','Nutrition and Fitness'),
    ('maternal_health','Maternal and Child Health'),
    ('universal_healthcare','Universal Healthcare Access'),
    ('other','Other'),
    ]


    name = models.CharField(max_length = 100)
    email = models.EmailField()
    interest = models.CharField(max_length = 100, choices = INTEREST_CHOICES)
    message = models.TextField(blank=True)
    registered_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"{self.name} - {self.interest}"
    
    