from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet,ViewSet
from rest_framework.decorators import action
from rest_framework.views import APIView
from .models import Book
from .serializers import BookSerializer, UserRegistrationSerializer, LoginSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

def generate_token(user):
    refresh = RefreshToken.for_user(user)
    return {
        "refresh":str(refresh),
        "access":str(refresh.access_token)
    }
class BookApiView(APIView):
    def get(self,request):
        books = Book.objects.all()
        serializer = BookSerializer(books,many =True)
        print(serializer)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = BookSerializer(data = request.data)
        print(request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class BookModelViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class=BookSerializer
    
class UserViewset(ViewSet):
    @action(detail=False,methods=['post'])
    def register(self,request):
        serializer=UserRegistrationSerializer(data = request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({'message':'User registration successfull'})
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False,methods=["post"])
    def login(self,request):
        serializer = LoginSerializer(data = request.data)
        print(serializer)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            tokens = generate_token(user)
            return Response({
                'message':'login successfully',
                'refresh':tokens['refresh'],
                'access':tokens['access']
            })
        return Response({'errors':serializer.errors},status=status.HTTP_401_UNAUTHORIZED)
            