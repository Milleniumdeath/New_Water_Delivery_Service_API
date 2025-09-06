from django.urls import path
from .views import *
from rest_framework_simplejwt.views import token_obtain_pair,token_refresh

urlpatterns = [
    path('token/', token_obtain_pair, name='token_obtain_pair'),
    path('token/refresh/', token_refresh, name='token_refresh'),
    path('register/', RegisterAPIView.as_view(), name = 'register'),
    path('users/', UserListAPIView.as_view(), name = 'all-users'),
    path('users/me/', MyAccountRetrieveAPIView.as_view(), name = 'my-account'),
    path('users/me/change-email/', TeacherStudentChangeEmailAPIView.as_view(), name = 'change-email'),
    path('users/me/change-password/', ChangePasswordAPIView.as_view(), name = 'change-password'),
]
