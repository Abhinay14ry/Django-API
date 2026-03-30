# from django.urls import path, include
# from .views import StudentAPIView
# urlpatterns = [
     
#      # path('category/',categorylist),
#      path('students/',StudentAPIView),
#      path('students/<int:pk>/',StudentAPIView)
# ]
from django.urls import path, include
from .views import categorylist, categoryDetail, tablelist, tableDetail
urlpatterns = [
   path('category/',categorylist),
   path('category/<id>/', categoryDetail),
   path('table/', tablelist),
   path('table/<id>/', tableDetail)

]