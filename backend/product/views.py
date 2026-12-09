from django.shortcuts import render

from .serializer import ProductSerializer
from .models import Product
from rest_framework.response import Response
from rest_framework.decorators import api_view


# Create your views here.

@api_view(['POST'])
def api_view(request):
    serialiser = ProductSerializer(data=request.data)
    if serialiser.is_valid():
        serialiser.save()
        return Response(serialiser.data, status=201)
    else:
        return Response({'details':'invalid data'}, status=400)
