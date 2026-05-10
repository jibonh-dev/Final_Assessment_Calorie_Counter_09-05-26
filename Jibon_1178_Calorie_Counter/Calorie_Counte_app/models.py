from django.db import models
from django.contrib.auth.models import User


class ProfileModel(models.Model):
    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='user_profile')
    name = models.CharField(max_length=200, blank=True, null=True)
    age = models.PositiveIntegerField(blank=True, null=True)
    weight = models.FloatField(blank=True, null=True) 
    height = models.FloatField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    bmr = models.FloatField(blank=True, null=True)

    def __str__(self):
        return self.name or self.user.username



class ConsumedCaloryModel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calories')
    item_name = models.CharField(max_length=100)
    calorie = models.FloatField(blank=True, null=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} ({self.calory})"