from django.contrib import admin
from .models import Business, Verification
@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ('id','name','city','phone','has_website','verified','created_at')
@admin.register(Verification)
class VerificationAdmin(admin.ModelAdmin):
    list_display = ('id','business','method','status','created_at')
