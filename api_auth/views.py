from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User

from .serializers import RegitrationSerializer
from .forms import LoginForm

@api_view(['POST'])
def register(request):
    serializer = RegitrationSerializer(data=request.data)
    data = dict()
    if serializer.is_valid():
        user = serializer.save()
        token = Token.objects.create(user=user)
        data['success'] = True
        data['token'] = token.key
        return Response(data, status=status.HTTP_201_CREATED)
    
@api_view(['POST'])
def login(request):
    form = LoginForm(data=request.POST)
    data = dict()
    if form.is_valid():
        user = User.objects.get(username=form.data.get('username'))
        if user.check_password(form.data.get('password')):
            token = Token.objects.get(user=user)
            data = dict(
                username=user.username,
                token=token.key
            )
            return Response(data, status=status.HTTP_200_OK)
        else:
            data = dict(
                password = ['Password is wrong']
            )
            return Response(data, status=status.HTTP_401_UNAUTHORIZED)
    return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)
            