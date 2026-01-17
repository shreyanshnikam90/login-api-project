from rest_framework import serializers


# -------- LOGIN SERIALIZER --------
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


# -------- REGISTER SERIALIZER --------
class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    mobile_number = serializers.CharField()
    
# -------- UPDATE USER SERIALIZER --------
class UpdateUserSerializer(serializers.Serializer):
    username = serializers.CharField(required=False)
    email = serializers.EmailField(required=False)
    password = serializers.CharField(write_only=True, required=False)
    mobile_number = serializers.CharField(required=False)
    
    