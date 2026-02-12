from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view

from products.models import Product
from products.serializers import ProductSerializer


@api_view(['GET'])
def get_info(request):
    data={
        'success': True,
        "message": 'hammasi joyida'
    }
    return Response(data)


@api_view(['POST'])
def create_product(request):
    serializer = ProductSerializer(data = request.data)
    if serializer.is_valid():
        serializer.save()

        data = {
            'success': True,
            "message": 'Product yaratildi',
            "data": serializer.data
        }
        return Response(data)