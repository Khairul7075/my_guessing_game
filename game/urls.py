from django.urls import path
from . import views   # import your views file

urlpatterns = [
    path('', views.home, name='home'),   # connect to home view
]
