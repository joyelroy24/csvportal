import csv
import io
from rest_framework import serializers
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from .models import UserAccount


class UserAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserAccount
        fields = ['name', 'email', 'age']

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Name must be a non-empty string.")
        return value.strip()

    def validate_email(self, value):
        try:
            validate_email(value)
        except ValidationError:
            raise serializers.ValidationError("Must be a valid email address.")
        return value

    def validate_age(self, value):
        if not isinstance(value, int) or value < 0 or value > 120:
            raise serializers.ValidationError("Age must be an integer between 0 and 120.")
        return value
