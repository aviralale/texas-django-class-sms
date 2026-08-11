from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
        read_only_fields = ['id', 'date_joined']

    def validate_phone_number(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Phone number must contain only digits.")
        return value
        
    def validate(self, data):
            # if data['first_name'].lower() == data['last_name'].lower():
        if data.get('first_name','').lower() == data.get('last_name','').lower():
            raise serializers.ValidationError("First name and last name cannot be the same.")
        return data