from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, FoodViewSet, TableViewSet, OrderViewSet, OrderItemViewSet

router = DefaultRouter()
router.register(r'category', CategoryViewSet)
router.register(r'food', FoodViewSet)
router.register(r'table', TableViewSet)
router.register(r'order', OrderViewSet)
router.register(r'orderitem', OrderItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

