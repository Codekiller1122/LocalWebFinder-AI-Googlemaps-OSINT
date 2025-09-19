from django.urls import path
from . import views

urlpatterns = [
    path('google/search/', views.google_search),
    path('businesses/', views.list_businesses),
    path('businesses/add/', views.add_business),
    path('verify/start-call/', views.start_call_verification),
    path('twilio/voice/', views.twilio_voice_webhook),
    path('twilio/recording/', views.twilio_recording),
    path('osint/check/', views.osint_check),
]
