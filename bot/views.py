# bot/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import TelegramUser
from .serializers import TelegramUserSerializer


# Команда `/register`
@api_view(['POST'])
def register_user(request):
    data = request.data
    nickname = data.get('nickname')
    print(f"api:  register_user data={data};  nickname={nickname}")

    if not nickname:
        return Response({'error': 'Nickname is required'}, status=status.HTTP_400_BAD_REQUEST)

    # Проверка уникальности nickname
    if TelegramUser.objects.filter(nickname=nickname).exists():
        print(f"api:  ERROR 400: register_user Nickname {nickname}  already exists")
        return Response({'error': 'Nickname already exists, choose another one'}, status=status.HTTP_400_BAD_REQUEST)

    # Создаём нового пользователя (НЕ по user_id!)
    user = TelegramUser.objects.create(
        user_id=data['user_id'],       # Telegram ID (одинаковый у всех с одного телефона)
        username=data.get('username', ''),
        nickname=nickname              # Уникальный системный ник
    )
    print(f"api:  register_user  201: OK  nickname={nickname}")
    serializer = TelegramUserSerializer(user)
    return Response(serializer.data, status=status.HTTP_201_CREATED)
# end register_user


# Команда `/myinfo`
@api_view(['GET'])
def get_user_info(request, nickname):
    print(f"api: /myinfo nickname={nickname}")
    try:
        user = TelegramUser.objects.get(nickname=nickname)
        serializer = TelegramUserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except TelegramUser.DoesNotExist:
        print(f"'User {nickname} not found")
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)


# Команда `/all_users
@api_view(['GET'])
def get_all_users(request):
    print(f"api: /all_users ")
    users = TelegramUser.objects.all().order_by("id")
    serializer = TelegramUserSerializer(users, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

# Команда `/all_users_sort
@api_view(['GET'])
def get_all_users_sorted(request):
    print(f"api: /all_users_sort ")
    users = TelegramUser.objects.all().order_by("nickname")
    serializer = TelegramUserSerializer(users, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# Команда `/test`
@api_view(['POST'])
def test(request):
    s1 = "===> bot api===> test(request) OK!"
    print(s1)
    return Response({'message': s1})

