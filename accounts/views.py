from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import LoginSerializer, RegisterSerializer, UpdateUserSerializer
from .models import UserProfile


# ================= LOGIN API (Class Based) =================
class LoginAPIView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {"error": "Invalid email or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not user.is_active:
            return Response(
                {"error": "User account is inactive"},
                status=status.HTTP_403_FORBIDDEN
            )

        user = authenticate(username=user.username, password=password)
        if not user:
            return Response(
                {"error": "Invalid email or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        return Response(
            {
                "message": "Login successful",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email
                }
            },
            status=status.HTTP_200_OK
        )


# ================= REGISTER API =================
@api_view(['GET', 'POST'])
def register_user(request):
    if request.method == 'GET':
        return Response({"message": "Register API is working"})

    serializer = RegisterSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    username = serializer.validated_data['username']
    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    mobile = serializer.validated_data['mobile_number']

    if User.objects.filter(email=email).exists():
        return Response({"error": "Email already registered"}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(username=username, email=email, password=password)
    UserProfile.objects.create(user=user, mobile_number=mobile)

    return Response(
        {
            "message": "User registered successfully",
            "user": {
                "username": user.username,
                "email": user.email,
                "mobile_number": mobile
            }
        },
        status=status.HTTP_201_CREATED
    )


# ================= UPDATE USER API =================
@api_view(['PUT'])
def update_user(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = UpdateUserSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ✅ Type hint added to remove yellow warning in IDE
    data: dict = serializer.validated_data

    # Username update
    if 'username' in data:
        user.username = data['username']

    # Email update
    if 'email' in data:
        if User.objects.filter(email=data['email']).exclude(id=user_id).exists():
            return Response({"error": "Email already exists"}, status=status.HTTP_400_BAD_REQUEST)
        user.email = data['email']

    # Password update
    if 'password' in data:
        user.set_password(data['password'])

    user.save()

    # Mobile number update
    if 'mobile_number' in data:
        profile, created = UserProfile.objects.get_or_create(user=user)
        profile.mobile_number = data['mobile_number']
        profile.save()

    return Response({"message": "User updated successfully"}, status=status.HTTP_200_OK)
