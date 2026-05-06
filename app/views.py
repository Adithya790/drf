from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet,ViewSet
from rest_framework.decorators import action
from rest_framework.views import APIView
from .models import Book, Task
from .serializers import BookSerializer, UserRegistrationSerializer, LoginSerializer, TaskSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser, IsAuthenticatedOrReadOnly
from .permissions import IsAdminOrOwner, IsOwnerOrReadOnly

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
    @action(detail=False,methods=["get"],permission_classes = [IsAuthenticated])
    def me(self,request):
        user =request.user
        return Response({
            'message':'User data',
            'username':user.username,
            'email':user.email
        })
    @action(detail=False,methods=["post"],permission_classes = [IsAuthenticated])
    def logout(self, request):
        try:
            refresh = request.data['refresh']
            token = RefreshToken(refresh)
            token.blacklist()
            return Response({'message':'Logged out successfully'})
        except Exception:
            return Response({'error':'Invalid refresh token'})


    class PermissionDemoViewsets(ViewSet):
        @action(detail=False, methods=['get'],permission_classes=[AllowAny])
        def open_route(self, request):
            return Response({"msg":"This is an open end point.."})
    
    @action(detail=False, methods=['get'],permission_classes=[IsAuthenticated])
    def only_logged_in(self, request):
        return Response({"msg":"This is an end point which is open to logged in users.."})
    
    @action(detail=False, methods=['get'],permission_classes=[IsAdminUser])
    def only_admin(self, request):
        return Response({"msg":"This is an end point which is open to only admin.."})
    
    @action(detail=False, methods=['get','post'],permission_classes=[IsAuthenticatedOrReadOnly])
    def read_or_write(self, request):
        if request.method == 'GET':
            return Response({"msg":"Anyone can read this"})
        return Response({"msg":"Only authenticated users are allowed to write."})

class PermissionDemoViewsets(ViewSet):
    @action(detail=False, methods=['get'],permission_classes=[AllowAny])
    def open_route(self, request):
        return Response({"msg":"This is an open end point.."})
    
    @action(detail=False, methods=['get'],permission_classes=[IsAuthenticated])
    def only_logged_in(self, request):
        return Response({"msg":"This is an end point which is open to logged in users.."})
    
    @action(detail=False, methods=['get'],permission_classes=[IsAdminUser])
    def only_admin(self, request):
        return Response({"msg":"This is an end point which is open to only admin.."})
    
    @action(detail=False, methods=['get','post'],permission_classes=[IsAuthenticatedOrReadOnly])
    def read_or_write(self, request):
        if request.method == 'GET':
            return Response({"msg":"Anyone can read this"})
        return Response({"msg":"Only authenticated users are allowed to write."})

class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all() # retreive all tasks
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated,IsOwnerOrReadOnly]
    
    def perform_create(self, serializer):
        serializer.save(owner = self.request.user)
        
    def get_permissions(self):
        if self.action == 'destroy':
            return [IsAuthenticated(),IsAdminOrOwner()]
        return super().get_permissions()