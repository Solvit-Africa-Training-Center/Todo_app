# apps/accounts/views.py
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import UserSerializer
from .tasks import send_welcome_email_task


@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    if request.method == "POST":
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            user.set_password(serializer.data['password'])
            user.save()

            # Send welcome email asynchronously
            send_welcome_email_task(
                user.first_name,
                user.last_name,
                user.email
            )
            return Response({
                'user': serializer.data,
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(request, username=username, password=password)
    if user is None:
        return Response({"detail": "Invalid username or password."}, status=status.HTTP_404_NOT_FOUND)

    refresh = RefreshToken.for_user(user)
    serializer = UserSerializer(user)

    return Response({"refresh": str(refresh), "access": str(refresh.access_token), "user": serializer.data}, status=status.HTTP_200_OK)

