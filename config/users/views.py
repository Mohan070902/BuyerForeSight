from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User
from .serializers import UserSerializer

# GET /users
@api_view(['GET'])
def get_users(request):
    users = User.objects.all()

    search = request.GET.get('search')
    sort = request.GET.get('sort')
    order = request.GET.get('order')

    if search:
        users = users.filter(name__icontains=search)

    if sort:
        if order == 'desc':
            sort = '-' + sort
        users = users.order_by(sort)

    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)


# GET /users/:id
@api_view(['GET'])
def get_user(request, id):
    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    serializer = UserSerializer(user)
    return Response(serializer.data)


# POST /users
@api_view(['GET'])
def create_user(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors)


# PUT /users/:id
@api_view(['PUT'])
def update_user(request, id):
    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    serializer = UserSerializer(user, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


# DELETE /users/:id
@api_view(['DELETE'])
def delete_user(request, id):
    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    user.delete()
    return Response({"message": "Deleted successfully"})