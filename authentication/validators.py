from rest_framework import serializers
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
import re
from django.utils.translation import gettext_lazy as _

def email_validator(value):
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, value):
        raise ValidationError("Enter a valid Email Format.")
    
mobile_number_validator = RegexValidator(
        regex=r'^[6-9]\d{9}$',
        message="Mobile number must be in correct format."
    )
    
def validate_password(password):
    if not 8 <= len(password) <= 15:
        raise ValidationError(_('Password must be between 8 and 20 characters long.'), code='password_length')

    password_regex = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$'
    if not re.match(password_regex, password):
        raise ValidationError(_('Password must contain at least one lowercase letter, one uppercase letter, one number, and one special character.'), code='password_complexity')

class UserRegisterValidator(serializers.Serializer):
    email = serializers.EmailField(required=True, allow_null=False, allow_blank=False, error_messages={
        'required': 'Email is required.',
        'null': 'Email cannot be null.',
        'blank': 'Email cannot be blank.'
    }, validators=[email_validator])
    password = serializers.CharField(required=True, allow_null=False, allow_blank=False, error_messages={
        'required': 'Password is required.',
        'null': 'Password cannot be null.',
        'blank': 'Password cannot be blank.'
    }, validators=[validate_password])
    country_id = serializers.CharField(required=True, allow_null=False, allow_blank=False, error_messages={
        'required': 'Password is required.',
        'null': 'Password cannot be null.',
        'blank': 'Password cannot be blank.'
    })

class UserLoginValidator(serializers.Serializer):
    email = serializers.EmailField(required=True, allow_null=False, allow_blank=False, error_messages={
        'required': 'Email is required.',
        'null': 'Email cannot be null.',
        'blank': 'Email cannot be blank.'
    }, validators=[email_validator])
    password = serializers.CharField(required=True, allow_null=False, allow_blank=False, error_messages={
        'required': 'Password is required.',
        'null': 'Password cannot be null.',
        'blank': 'Password cannot be blank.'
    }, validators=[validate_password])