from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import ItemModel
from .serializers import ItemSerializer

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def get_items(request, format=None):
    print('get items')
    print(request.user)
    print(request.auth)
    items = ItemModel.objects.all()
    # print(items)
    serializer = ItemSerializer(items, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET', 'PUT', 'DELETE'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def get_item(request, id, format=None):
    try:
        item = ItemModel.objects.get(id=id)
        print(item)
    except ItemModel.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        serializer = ItemSerializer(item, many=False)
    elif request.method == 'PUT':
        serializer = ItemSerializer(item, data=request.data)
        if serializer.is_valid():
            serializer.save()
    elif request.name == 'DELETE':
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    return Response(serializer.data)
        
@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def create_item(request, format=None):
    serializer = ItemSerializer(data=request.data)
    if serializer.is_valid():
        print(serializer.validated_data)
        serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)
    
