

# from rest_framework.decorators import api_view
# from .models import Student
# from .serializer import StudentSerializer
# from rest_framework.response import Response
# from rest_framework import status
# @api_view(['GET','POST'])
# def StudentAPIView(request,pk=None):
#     if request.method=='GET':
#         if pk is not None:
#             try:
#                 student=Student.objects.get(pk=pk)
#             except Student.DoesNotExist:
#                 return Response({'error':"Abhinay noob not found"},status=status.HTTP_404_NOT_FOUND)

#         student=Student.objects.all()
#         serializer=StudentSerializer(student,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
    
#     elif request.method =='POST':
#         data=request.data
#         serializer=StudentSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Category, OrderItem, Table
from .serializer import CategorySerializer, TableSerializer
# Create your views here.

@api_view(['GET','POST'])
def categorylist(request):
   if request.method == 'GET':
      category = Category.objects.all()
      serializer = CategorySerializer(category, many = True)        # serialize : python objects convert to json
      return Response(serializer.data)
   
   elif request.method == "POST":
      serializer = CategorySerializer(data = request.data)
      serializer.is_valid(raise_exception=True)
      serializer.save()
      return Response(serializer.data)

@api_view(['GET','DELETE'])
def categoryDetail(request, id):
   category = Category.objects.get(id = id)
   if request.method == 'GET':
      serializer = CategorySerializer(category)        # serialize : python objects convert to json
      return Response(serializer.data)
   
   elif request.method == 'DELETE':
      items = OrderItem.objects.filter(food__category = category).count()
      if items > 0:
         return Response({"detail":"Protected Error: Category can't be deleted. Related to OrderItem"})
      category.delete()
      return Response({"detail":"Data has be deleted."})

# tablelist

@api_view(['GET','POST'])
def tablelist(request):
   if request.method == 'GET':
      tables = Table.objects.all()
      serializer = TableSerializer(tables, many = True)
      return Response(serializer.data)
   
   elif request.method == "POST":
      serializer = TableSerializer(data = request.data)
      serializer.is_valid(raise_exception=True)
      serializer.save()
      return Response(serializer.data)

@api_view(['GET','PUT','DELETE'])
def tableDetail(request, id):
   table = Table.objects.get(id = id)
   if request.method == 'GET':
      serializer = TableSerializer(table)
      return Response(serializer.data)
   
   elif request.method == 'PUT':
      serializer = TableSerializer(table, data=request.data)
      serializer.is_valid(raise_exception=True)
      serializer.save()
      return Response(serializer.data)
   
   elif request.method == 'DELETE':
      table.delete()
      return Response(status=status.HTTP_204_NO_CONTENT)

