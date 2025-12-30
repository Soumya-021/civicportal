from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('report/', views.add_complaint, name='add_complaint'),
    path('my-complaints/', views.my_complaints, name='my_complaints'),
]
