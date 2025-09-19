from rest_framework import serializers
from .models import Business, Verification
class VerificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Verification
        fields = '__all__'
class BusinessSerializer(serializers.ModelSerializer):
    verifications = VerificationSerializer(many=True, read_only=True)
    class Meta:
        model = Business
        fields = '__all__'
