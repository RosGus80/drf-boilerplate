from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from users.models import User
from users.serializers import SignUpSerializer, UserFrontSerializer


# Create your views here.


class UserCreateAPIView(generics.CreateAPIView):
    model = User
    serializer_class = SignUpSerializer


class UserRetrieveAPIView(generics.RetrieveAPIView):
    serializer_class = UserFrontSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return User.objects.filter(id=self.request.user.id)


class UserUpdateAPIView(generics.UpdateAPIView):
    serializer_class = UserFrontSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return User.objects.filter(id=self.request.user.id)
    


class UserDeleteAPIView(generics.DestroyAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = UserFrontSerializer
    
    def get_queryset(self):
        return User.objects.get(id=self.request.user.id)

    

class CurrentUserView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        avatar_url = request.user.avatar.url if request.user.avatar else None

        return Response({
            "id": request.user.id,
            "email": request.user.email,
            "username": request.user.username,
            "avatar": avatar_url,
        })
    