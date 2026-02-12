from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view

from products.models import Product
from products.serializers import ProductSerializer
from rest_framework.exceptions import ValidationError
from .models import Product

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
    raise ValidationError(serializer.errors)


@api_view(['GET'])
def list_product(request):
    products = Product.objects.all()[::-1]
    serializer = ProductSerializer(products, many=True)
    if len(products) == 0:
        raise ValidationError('Malumot yoq')
    serializer = ProductSerializer(products, many=True)
    data = {
        'success': True,
        "message": 'Products',
        "data": serializer.data
    }
    return Response(data)



@api_view(['GET'])
def detail_product(request,pk):
    product = Product.objects.filter(pk=pk).first()
    if product is None:
        raise ValidationError('Malumot topilmadi')
    serializer = ProductSerializer(product)

    data = {
        'success': True,
        "message": 'Product',
        "data": serializer.data
    }
    return Response(data)



@api_view(['PUT'])
def update_product(request,pk):
    product = Product.objects.filter(pk=pk).first()
    if product is None:
        raise ValidationError('Malumot yoq')
    serializer = ProductSerializer(product,data = request.data)
    if serializer.is_valid():
        serializer.save()

        data = {
            'success': True,
            "message": 'Product yangilandi',
            "data": serializer.data
        }
        return Response(data)
    raise ValidationError(serializer.errors)


@api_view(['PATCH'])
def patch_product(request,pk):
    product = Product.objects.filter(pk=pk).first()
    if product is None:
        raise ValidationError('Malumot yoq')
    serializer = ProductSerializer(product, data = request.data, partial = True)
    if serializer.is_valid():
        serializer.save()
        data = {
            'success': True,
            "message": 'Product yangilandi',
            "data": serializer.data
        }
        return Response(data)
    raise ValidationError(serializer.errors)


@api_view(['DELETE'])
def delete_product(request, pk):
    product = Product.objects.filter(pk=pk).first()
    if product is None:
        raise ValidationError('Malumot topilmadi')

    product.delete()

    data = {
        'success': True,
        "message": 'Product ochirildi'
    }
    return Response(data)
