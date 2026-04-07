

from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
     path('', views.allemployee, name="allemployee"),
      path('allemployee/', views.allemployee, name="allemployee"),
        path('singleemployee/<int:empid>', views.singleemployee, name="singleemployee"),
          path('addemployee/', views.addemployee, name="addemployee"),
             path('deleteemployee/<int:empid>/', views.deleteemployee, name='deleteemployee'),
              path('updateemployee/<int:empid>/', views.updateemployee, name='updateemployee'),
         path('doupdateemployee/<int:empid>/', views.doupdateemployee, name='doupdateemployee')
]