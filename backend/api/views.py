from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def api_view(request, *args, **kwargs):
    data = {
        'name':'Jonathane',
        'age': 29
    }
    return JsonResponse(data)
