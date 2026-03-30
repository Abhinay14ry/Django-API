from rest_framework import serializers
from .models import Category, Table

class CategorySerializer(serializers.Serializer):
   id = serializers.IntegerField(read_only=True)
   name = serializers.CharField()
   
   def create(self, validated_data):
      category = Category.objects.create(name = validated_data.get('name'))
      return category
   
# validated_data = {"name":"new data"}

class TableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = '__all__'

# from rest_framework import serializers
# from .models import Student
# class StudentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model=Student
#         fields="__all__"
