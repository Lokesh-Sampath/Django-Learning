from django.shortcuts import get_object_or_404
from rest_framework import generics, mixins, permissions, authentication
from rest_framework.response import Response
from rest_framework.decorators import api_view

from products.models import Product
from products.serializers import ProductSerializer

from api.permissions import IsStaffEditorPermission
from api.authentication import TokenAuthentication
from api.mixins import StaffEditorPermissionMixin, UserQuerySetMixin
from .validators import validate_title_no_hello
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication





class ProductDetailAPI(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

product_detail_view = ProductDetailAPI.as_view()



class ProductListCreateAPI(
    StaffEditorPermissionMixin,
    UserQuerySetMixin,
    generics.ListCreateAPIView
):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    # authentication_classes = [
    #     authentication.SessionAuthentication,
    #     TokenAuthentication
    # ]
    # permission_classes = [
    #     IsStaffEditorPermission
    # ]
    
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        email = serializer.validated_data.get('email', None)
        title = serializer.validated_data.get('title')
        content = serializer.validated_data.get('content')

        if not content:
            content = title

        serializer.save(user=self.request.user,content=content)
        
    # def get_queryset(self, *args, **kwargs):
    #     qs = super().get_queryset(*args, **kwargs)
    #     request = self.request
    #     user = request.user
    #     # print(request.user)
    #     if not user.is_authenticated:
    #         return Product.objects.none()
    #     return qs.filter(user=request.user)
   

product_list_create_view = ProductListCreateAPI.as_view()

    
class ProductUpdateAPI(
    UserQuerySetMixin,
    StaffEditorPermissionMixin,
    generics.UpdateAPIView
):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'

    def perform_update(self, serializer):
        instance = serializer.save()
        if not instance.content:
            instance.content = instance.title
            instance.save()

product_update_view = ProductUpdateAPI.as_view()


class ProductDeleteAPI( 
    UserQuerySetMixin,
    StaffEditorPermissionMixin,
    generics.DestroyAPIView
):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'

product_delete_view = ProductDeleteAPI.as_view()


@api_view(['GET', 'POST'])
def product_alt_view(request, pk=None):

    if request.method == 'GET':
        if pk:
            product = get_object_or_404(Product, pk=pk)
            serializer = ProductSerializer(product)
            return Response(serializer.data)

        queryset = Product.objects.all()
        serializer = ProductSerializer(queryset, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        title = serializer.validated_data.get('title')
        content = serializer.validated_data.get('content')

        if not content:
            content = title

        serializer.save(content=content)
        return Response(serializer.data)


class ProductMixinView(
    StaffEditorPermissionMixin,
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView
):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'

    def get(self, request, *args, **kwargs):
        if kwargs.get('pk'):
            return self.retrieve(request, *args, **kwargs)
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

product_mixin_view = ProductMixinView.as_view()





# from django.shortcuts import render
# from rest_framework import generics, mixins, permissions, authentication
# from .models import Product
# from .serializers import ProductSerializer
# from django.shortcuts import render
# from django.http import JsonResponse, HttpResponse
# import requests
# import json 
# from products.models import Product
# from django.forms.models import model_to_dict
# from rest_framework.response import Response
# from rest_framework.decorators import api_view
# from products.serializers import ProductSerializer
# from django.shortcuts import get_object_or_404
# from api.permissions import IsStaffEditorPermission
# from api.authentication import TokenAuthentication
# from api.mixins import StaffEditorPermissionMixin
 

# # Create your views here.

# class ProductDetailedAPI(generics.RetrieveAPIView):
#      queryset = Product.objects.all() # the data for the api 
#      serializer_class = ProductSerializer #“When you send data back to the client, use this serializer.”
     
# product_detailed_view = ProductDetailedAPI.as_view()    

# # class ProductCreateAPI(generics.CreateAPIView):
# #     queryset = Product.objects.all()
# #     serializer_class = ProductSerializer
# # product_create_view = ProductCreateAPI.as_view()

# class ProductListCreateAPI(
#     StaffEditorPermisson,
#     generics.ListCreateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#     authentication_classes = [authentication.SessionAuthentication, TokenAuthentication]
#     permission_classes = [IsStaffEditorPermission, permissions.IsAdminUser]
    
    
#     def perform_create(self,serializer):
#         title = serializer.validated_data.get('title')
#         content = serializer.validated_data.get('content') or None
#         if content is None : 
#             content = title
#         serializer.save(content=content)    
# product_list_create_view = ProductListCreateAPI.as_view()


# class ProductUpdateAPIView(
#     StaffEditorPermissionMixin,
#     generics.UpdateAPIView):
    
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#     lookup_field = 'pk'
    
#     def perform_update(self, serializer):
#             instance = serializer.save()
#             if not instance.content:
#                 instance.content = instance.title    

# product_update_view = ProductUpdateAPIView.as_view()

# class ProductDestroyAPIView(
#     StaffEditorPermissionMixin,
#     generics.DestroyAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#     look_field = 'pk'
    
#     def perform_destroy(self, instance):
#        super().perform_destroy(instance)
        
# product_delete_view = ProductDestroyAPIView.as_view()
      
# @api_view(['POST','GET'])
# def product_alt_view(request,pk =None, *args, **kargs):
    
#     if request.method == 'GET':
        
#         if pk is not None:
#             obj = get_object_or_404(Product, pk=pk)
#             data = ProductSerializer(obj,many=False).data
#             return Response(data)
            
#         else :       
#           queryset = Product.objects.all()
#           data = ProductSerializer(queryset,many=True).data
#           return Response(data)
    
    
#     if request.method == 'POST':
#        serializer = ProductSerializer(data=request.data)
#        if serializer.is_valid(raise_exception=True):
#         # print(serializer.data)
#             title = serializer.validated_data.get('title')
#             content = serializer.validated_data.get('content') or None
#             if content is None : 
#                 content = title
#             serializer.save(content=content) 
#             return Response(serializer.data)
#     return Response({"invalid" : "Not good data"},status=400)



# class ProductMixinView(
#     StaffEditorPermissionMixin,
#     mixins.ListModelMixin,
#     mixins.CreateModelMixin,
#     mixins.RetrieveModelMixin,
#     mixins.UpdateModelMixin,
#     mixins.DestroyModelMixin,
#     generics.GenericAPIView
# ):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#     lookup_field = 'pk'

#     def get(self, request, *args, **kwargs):
#         pk = kwargs.get('pk')
#         if pk:
#             return self.retrieve(request, *args, **kwargs)
#         return self.list(request, *args, **kwargs)

#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)

#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)

#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)
# product_mixin_view = ProductMixinView.as_view()
   