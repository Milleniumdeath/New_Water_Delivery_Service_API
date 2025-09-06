from django.shortcuts import render
from rest_framework import status
from rest_framework.generics import *
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .permissions import IsAdmin, IsteacherOrStudent
from .serializers import *
from .models import *

class RegisterAPIView(CreateAPIView):
    permission_classes = [AllowAny,]

    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class UserListAPIView(ListAPIView):
    permission_classes = [IsAdmin,]

    queryset = User.objects.all()
    serializer_class = UserSafeSerializer

class MyAccountRetrieveAPIView(RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSafeSerializer

    def get_object(self):
        return self.request.user

class TeacherStudentChangeEmailAPIView(APIView):
    permission_classes = [IsteacherOrStudent,]

    def put(self, request):
        user = self.request.user
        serializer = TeacherStudentChangeEmailSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = {
                "succes": True,
                "message": "Succesfully updated email address! ",
                "new_email": serializer.data["email"]
            }
            return Response(response, status=status.HTTP_200_OK)
        return Response({"succes": False, "error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

class ChangePasswordAPIView(APIView):
    def put(self, request):
        user = self.request.user
        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid():
            if user.check_password(serializer.data['old_password']):
                user.set_password(serializer.data['new_password'])
                return Response({"succes": True, "message": "Successfully changed password"})
            else:
                return Response({"succes": False, "message": "Wrong password"})

        return Response({"succes": False, "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)



