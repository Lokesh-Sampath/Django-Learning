from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
import requests
import json 
from products.models import Product
from django.forms.models import model_to_dict
from rest_framework.response import Response
from rest_framework.decorators import api_view
from products.serializers import ProductSerializer


# Create your views here.
@api_view(['POST'])
def api_home(request, *args, **kargs):
    
    data = request.data
    
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid(raise_exception=True):
        # print(serializer.data)
        instance = serializer.save()
        print(instance)
        return Response(serializer.data)
    
    # print(request.GET)
    # print(request.POST)
    
    # body = request.body
    # data  = {}
    
    # try:
    #     data = json.load(body)
    # except:
    #     pass
    # data['params'] = dict(request.GET);
    # data['headers'] = dict(request.headers)
    # data['content_type'] = request.content_type; 
    
    # instance = Product.objects.all().order_by('?').first()
    # data = {}
    
    # if instance:
        # data['title'] = data_model.title
        # data['content'] = data_model.content
        # data['price'] = data_model.price
        
        # data = model_to_dict(data_model, fields=['title','content','price','sale_price','discount_price'])
        # data = ProductSerializer(instance).data
        
    
    return Response({"invalid" : "Not good data"},status=400)

