from django.shortcuts import render

from .serializer import ProductSerializer
from .models import Product
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import generics

#Here we use base view django rest framework
# Detail view
class DetailProductview(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    

# Create 
class CreateProductView(generics.CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
#update
class UpdateProductView(generics.UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
# Delete
class DeleteProductView(generics.DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'
    
# View / 
class ListProductView(generics.ListAPIView): 
    # or We can use ListCreateAPIView
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    # add filter
    def get_queryset(self):
        return super().get_queryset().filter(name='Raisin')
    