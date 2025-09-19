from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()

class Business(models.Model):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=500, blank=True)
    city = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    website = models.URLField(blank=True, null=True)
    has_website = models.BooleanField(default=False)
    lat = models.FloatField(null=True, blank=True)
    lng = models.FloatField(null=True, blank=True)
    source = models.CharField(max_length=100, blank=True)  # e.g., google_places, directory, social
    added_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)
    verified = models.BooleanField(default=False)
    verification_notes = models.TextField(blank=True)
    def __str__(self):
        return self.name

class Verification(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name='verifications')
    method = models.CharField(max_length=50)  # call, sms, osint
    status = models.CharField(max_length=30, default='pending')  # pending, success, failed
    details = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
