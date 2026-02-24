from django.urls import path
from jinja_app import views

urlpatterns=[
    path('',views.home,name='home'),
    path('about2/',views.about2,name='my_about2')
    
]