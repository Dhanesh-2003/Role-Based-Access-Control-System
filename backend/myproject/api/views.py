from .serializer import RegisterSerializer, CustomLoginSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import CustomUser
from rest_framework.generics import CreateAPIView, ListAPIView
from rest_framework.response import Response
from rest_framework import status



class RegisterView(CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            # Return success message + empty fields
            return Response(
                {
                    "message": "User registered successfully",
                    "fields": {
                        "username": "",
                        "email": "",
                        "password": "",
                        "role": ""
                    }
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=400)
    


class Apiview(ListAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer

class LoginView(TokenObtainPairView):
    serializer_class = CustomLoginSerializer
