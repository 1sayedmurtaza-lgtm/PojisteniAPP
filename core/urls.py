from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('new/', views.new_insured, name='new_insured'),
    path('detail/<int:id>/', views.detail, name='detail'),
    path('detail/<int:id>/delete/', views.delete_insured, name='delete_insured'),
    path('detail/<int:id>/edit/', views.edit_insured, name='edit_insured'),
    path('detail/<int:id>/add-insurance/', views.add_insurance, name='add_insurance'),
]