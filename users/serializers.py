from rest_framework import serializers
from django.core import exceptions
import django.contrib.auth.password_validation as validators

from users.models import User

 
class UserFrontSerializer(serializers.ModelSerializer):
    """"""
    class Meta:
        model = User
        fields = ('id', 'email', 'username', 'avatar')
        read_only_fields = ('id', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].required = False
        self.fields['avatar'].required = False


class SignUpSerializer(serializers.ModelSerializer):
    """"""
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('email', 'password')

    def validate(self, data):
        user = User(**data)
        password = data.get('password')
        errors = dict()
        try:
            validators.validate_password(password=password, user=user)
        except exceptions.ValidationError as e:
            errors['password'] = list(e.messages)
        if errors:
            raise serializers.ValidationError(errors)

        return super(SignUpSerializer, self).validate(data)

    def create(self, validated_data):
        user = User(
            email=validated_data['email']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user
