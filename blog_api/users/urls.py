from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .views import RegisterView, ProfileView


@api_view(['GET'])
def users_root(request):
    return Response({
        'register': request.build_absolute_uri('register/'),
        'token': request.build_absolute_uri('token/'),
        'token_refresh': request.build_absolute_uri('token/refresh/'),
        'profile': request.build_absolute_uri('profile/'),
    })


urlpatterns = [
    path('', users_root, name='users-root'),
    path('register/', RegisterView.as_view(), name='register'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', ProfileView.as_view(), name='profile'),
]
