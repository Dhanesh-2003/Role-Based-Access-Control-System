import re
from rest_framework import serializers
from .models import CustomUser
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True,required = True)
    email = serializers.EmailField(required = True)
    
    class Meta:
        model = CustomUser
        fields = ['id','username','email','password','role']
        
        
        
    def validate_username(self, value):
        if CustomUser.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username is already taken.")
        return value    
        
    def validate_password(self, value):
        """
        Validate password using regex rules.
        """

        # At least 1 uppercase A–Z
        if not re.search(r"[A-Z]", value):
            raise serializers.ValidationError("Password must contain at least one uppercase letter.")

        # At least 1 lowercase a–z
        if not re.search(r"[a-z]", value):
            raise serializers.ValidationError("Password must contain at least one lowercase letter.")

        # At least 1 digit 0–9
        if not re.search(r"[0-9]", value):
            raise serializers.ValidationError("Password must contain at least one number.")

        # At least 1 special character
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
            raise serializers.ValidationError("Password must contain at least one special character.")

        # Length check (optional but recommended)
        if len(value) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters long.")

        return value
    
    def validate_email(self, value):

        # 1. Check valid email format (Django handles basic email format)
        email_regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$"
        if not re.match(email_regex, value):
            raise serializers.ValidationError("Enter a valid email address.")

        # 2. Check email is unique (not already registered)
        if CustomUser.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email is already registered.")

        # 3. Optional: allow only certain domains
        # Example: only gmail and yahoo allowed
        allowed_domains = ['gmail.com', 'yahoo.com']
        domain = value.split('@')[-1]
        if domain not in allowed_domains:
            raise serializers.ValidationError("Only Gmail and Yahoo emails are allowed.")

        return value
    
    
    

    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email'],
            role=validated_data.get('role','customer')
            )  
        return user    
        
        


class CustomLoginSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["role"] = user.role   
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        data["role"] = self.user.role  
        return data
