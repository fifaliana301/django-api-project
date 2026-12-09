from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
# here request is instance of HttpRequest
def api_view(request, *args, **kwargs):
    data_user = {
        'name':'B boy Canonic',
        'age': 29
    }
    return JsonResponse(data_user)
