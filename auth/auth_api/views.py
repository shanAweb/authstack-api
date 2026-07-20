from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework import status, permissions
from .serializers import RegisterSerializer
from rest_framework_simplejwt.token_blacklist.models import OutstandingToken, BlacklistedToken
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        tokens = OutstandingToken.objects.filter(user=request.user)
        for token in tokens:
            BlacklistedToken.objects.get_or_create(token=token)
        return Response(status=status.HTTP_205_RESET_CONTENT)
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def meView(request, *args, **kwargs):
    email = request.user.email
    username = request.user.username
    return Response({'email': email, 'username': username})


