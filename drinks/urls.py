
from django.urls import path
from . import views

urlpatterns = [
    path('drinks/', views.drink_list),
    path('drinks/<int:drink_id>', views.drink_by_id)
]
