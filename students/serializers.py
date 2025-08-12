from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
        read_only_fields = ['id', 'admission_date']
        
    def validate_email(self, value):
        # Check if email already exists (case-insensitive)
        if Student.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("A student with this email already exists.")
        return value
