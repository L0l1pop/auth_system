from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken

from user.models import MyUser
from user.serializers import RegisterSerializer, LoginSerializer, UserSerializer, UpdateUserSerializer
from user.permissions import IsAuthenticated, IsAdmin, IsOwnerOrAdmin


class AuthViewSet(viewsets.ViewSet):
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def register(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'message': 'Регистрация прошла успешно',
                'user': UserSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def login(self, request):
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']
        
        try:
            user = MyUser.objects.get(email=email)
        except MyUser.DoesNotExist:
            return Response({
                'error': 'Неверные учетные данные'
            }, status=status.HTTP_401_UNAUTHORIZED)
        
        if not user.is_active:
            return Response({
                'error': 'Аккаунт деактивирован'
            }, status=status.HTTP_403_FORBIDDEN)
        
        if not user.check_password(password):
            return Response({
                'error': 'Неверные учетные данные'
            }, status=status.HTTP_401_UNAUTHORIZED)
        
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': UserSerializer(user).data
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout(self, request):
        try:
            refresh_token = request.data.get('refresh')
            if not refresh_token:
                return Response({
                    'error': 'Требуется refresh токен'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            token = RefreshToken(refresh_token)
            token.blacklist()
            
            return Response({
                'message': 'Вы успешно вышли из системы'
            }, status=status.HTTP_200_OK)
        except Exception:
            return Response({
                'error': 'Неверный токен'
            }, status=status.HTTP_400_BAD_REQUEST)


class ProfileViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        return Response({
            'user': UserSerializer(request.user).data
        })
    
    @action(detail=False, methods=['put', 'patch'])
    def update_profile(self, request):
        serializer = UpdateUserSerializer(
            request.user,
            data=request.data,
            partial=request.method == 'PATCH'
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Профиль успешно обновлен',
                'user': serializer.data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['delete'])
    def delete_account(self, request):
        request.user.is_active = False
        request.user.save()
        
        return Response({
            'message': 'Аккаунт успешно удален'
        }, status=status.HTTP_200_OK)


class AdminViewSet(viewsets.ViewSet):
    permission_classes = [IsAdmin]
    
    @action(detail=False, methods=['get'])
    def users(self, request):
        users = MyUser.objects.all().order_by('-date_joined')
        return Response({
            'count': users.count(),
            'users': UserSerializer(users, many=True).data
        })
    
    @action(detail=False, methods=['post'])
    def make_admin(self, request):
        user_id = request.data.get('user_id')
        if not user_id:
            return Response({
                'error': 'Укажите user_id'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            user = MyUser.objects.get(id=user_id)
            user.is_admin = True
            user.save()
            
            return Response({
                'message': f'Пользователь {user.email} назначен администратором',
                'user': UserSerializer(user).data
            })
        except MyUser.DoesNotExist:
            return Response({
                'error': 'Пользователь не найден'
            }, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['post'])
    def remove_admin(self, request):
        user_id = request.data.get('user_id')
        if not user_id:
            return Response({
                'error': 'Укажите user_id'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            user = MyUser.objects.get(id=user_id)
            
            if user.id == request.user.id:
                return Response({
                    'error': 'Нельзя снять права администратора у самого себя'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            user.is_admin = False
            user.save()
            
            return Response({
                'message': f'Права администратора сняты с {user.email}',
                'user': UserSerializer(user).data
            })
        except MyUser.DoesNotExist:
            return Response({
                'error': 'Пользователь не найден'
            }, status=status.HTTP_404_NOT_FOUND)
