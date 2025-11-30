from .models import job
from rest_framework import serializers

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = job
        fields = '__all__'