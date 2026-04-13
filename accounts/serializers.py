from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from accounts.models import CustomUser


class UserDetailSerializer(serializers.ModelSerializer):
    """Serializer for user details in responses."""
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'name', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = CustomUser
        fields = ['email', 'name', 'password', 'password_confirm']

    def validate_email(self, value):
        """Check that email is unique."""
        if CustomUser.objects.filter(email=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate(self, data):
        """Validate that passwords match."""
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({'password': 'Passwords do not match.'})
        return data

    def create(self, validated_data):
        """Create user and return with tokens."""
        validated_data.pop('password_confirm')
        user = CustomUser.objects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            username=validated_data['email'],
            password=validated_data['password'],
        )
        return user


class UserLoginSerializer(serializers.Serializer):
    """Serializer for user login."""
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        """Validate email and password."""
        email = data.get('email')
        password = data.get('password')

        try:
            user = CustomUser.objects.get(email=email)
        except CustomUser.DoesNotExist:
            raise serializers.ValidationError({'email': 'User with this email does not exist.'})

        if not user.check_password(password):
            raise serializers.ValidationError({'password': 'Invalid password.'})

        data['user'] = user
        return data


class RefreshTokenSerializer(serializers.Serializer):
    """Serializer for JWT token refresh."""
    refresh = serializers.CharField(write_only=True)

    def validate(self, data):
        """Validate and get new access token from refresh token."""
        refresh = data.get('refresh')
        try:
            token = RefreshToken(refresh)
            data['access'] = str(token.access_token)
        except Exception as e:
            raise serializers.ValidationError({'refresh': 'Invalid refresh token.'})
        return data

