from django.shortcuts import render

from .serializer import ProductSerializer
from .models import Product
from rest_framework.response import Response
from rest_framework.decorators import api_view


# Create your views here.

@api_view(['GET'])
def api_view(request):
    query = Product.objects.all().order_by('?').first()
    data = {}
    if query:
        # data = model_to_dict(query, fields=('name', 'price', 'get_discount')) # Limite de model model_to_dict
        data = ProductSerializer(query).data
    return Response(data)
