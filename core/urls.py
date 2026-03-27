from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('novy/', views.novy_pojistenec, name='novy_pojistenec'),
    path('detail/<int:id>/', views.detail, name='detail'),
    # This name MUST match what you use in detail.html
    path('detail/<int:id>/odstranit/', views.odstranit_pojistence, name='odstranit_pojistence'),
    path('detail/<int:id>/editovat/', views.editovat_pojistence, name='editovat_pojistence'),
    path('detail/<int:id>/pridat-pojisteni/', views.pridat_pojisteni, name='pridat_pojisteni'),
]