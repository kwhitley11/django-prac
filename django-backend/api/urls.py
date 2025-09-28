from django.urls import path
from .views import hello, items_list

urlpatterns = [
    path('hello/', hello),
    path('items/', items_list),
]
