from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.forms.models import model_to_dict
import json

from .models import Item


# Create your views here.
def hello(request):
    return JsonResponse({"message": "Hello from Django!"})

@csrf_exempt
@require_http_methods(["GET", "POST"])
def items_list(request):
    if request.method == "GET":
        items = list(Item.objects.values())
        return JsonResponse(items, safe=False)
    
    if request.method == "POST":
        data = json.loads(request.body)
        item = Item.objects.create(
            name = data.get("name", ""), 
            description = data.get("description", ""),
            quantity = data.get("quantity", 0)
        )
        return JsonResponse(model_to_dict(item), status=201)
