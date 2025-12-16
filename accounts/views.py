# specific locations for these tools
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
# Note the dot (.) before serializers, meaning "in this same folder"
from .serializers import UserSerializer
from django.contrib.auth import authenticate



class SignupView(APIView): # No 'methods=' here
    
    # Define the function for POST requests
    def post(self, request):
        # 1. Pass data to serializer
        serializer = UserSerializer(data=request.data)

        # 2. Check validity
        if serializer.is_valid():
            serializer.save()
            # 3. Return a Response Object (not just the code)
            return Response({"message": "User created!"}, status=status.HTTP_201_CREATED)
        
        # 4. If invalid, return errors
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    def post(self, request):
        # 1. Get the data (You did this correctly!)
        email = request.data.get('email')
        password = request.data.get('password')

        # 2. THE CHECK (This is the new part)
        # We ask Django: "Is there a user with this email and password?"
        user = authenticate(username=email, password=password)

        # 3. The Decision
        if user is not None:
            # Success! (200 OK, not 201 Created)
            return Response({"message": "Welcome back!"}, status=status.HTTP_200_OK)
        
        # Failure! (401 Unauthorized)
        return Response({"error": "Invalid Credentials"}, status=status.HTTP_401_UNAUTHORIZED)