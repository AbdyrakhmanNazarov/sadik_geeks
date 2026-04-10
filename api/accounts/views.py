from django.contrib.auth import get_user_model

from rest_framework import generics, permissions
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import (
    UserSerializer,
    RegisterSerializer,
    UserUpdateSerializer
)

User = get_user_model()


# 🔐 JWT TOKENS
def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        "refresh": str(refresh),
        "access": str(refresh.access_token),
    }


# 🟢 REGISTER (ОТКРЫТЫЙ)
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


# 🔐 LOGIN (ОТКРЫТЫЙ)
class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response(
                {"error": "email и password обязательны"},
                status=400
            )

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {"error": "Неверный email или пароль"},
                status=400
            )

        if not user.check_password(password):
            return Response(
                {"error": "Неверный email или пароль"},
                status=400
            )

        return Response({
            "user": UserSerializer(user).data,
            "tokens": get_tokens_for_user(user)
        })


# 👤 PROFILE (ТОЛЬКО ДЛЯ АВТОРИЗОВАННЫХ)
class ProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


# ✏️ UPDATE PROFILE (ТОЛЬКО ДЛЯ АВТОРИЗОВАННЫХ)
class ProfileUpdateView(generics.UpdateAPIView):
    serializer_class = UserUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

    def perform_update(self, serializer):
        serializer.save()


# 🚪 LOGOUT (JWT BLACKLIST)
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        refresh_token = request.data.get("refresh")

        if not refresh_token:
            return Response(
                {"error": "refresh token обязателен"},
                status=400
            )

        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message": "Вы вышли из системы"})
        except Exception:
            return Response(
                {"error": "Невалидный token"},
                status=400
            )