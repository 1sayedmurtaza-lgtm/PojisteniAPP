from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('novy/', views.novy_pojistenec, name='novy_pojistenec'),
    path('detail/<int:id>/', views.detail, name='detail'),
]

urlpatterns = [
    path('', views.index, name='index'),
    path('novy/', views.novy_pojistenec, name='novy_pojistenec'),
    path('detail/<int:id>/', views.detail, name='detail'),
    # New paths below:
    path('detail/<int:id>/odstranit/', views.odstranit_pojistence, name='odstranit_pojistence'),
    path('detail/<int:id>/editovat/', views.editovat_pojistence, name='editovat_pojistence'),
    path('detail/<int:id>/pridat-pojisteni/', views.pridat_pojisteni, name='pridat_pojisteni'),
]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('novy/', views.novy_pojistenec, name='novy_pojistenec'),
    path('detail/<int:id>/', views.detail, name='detail'),
    path('detail/<int:id>/odstranit/', views.odstranit_pojistence, name='odstranit_pojistence'),
    path('detail/<int:id>/editovat/', views.editovat_pojistence, name='editovat_pojistence'),
    path('detail/<int:id>/pridat-pojisteni/', views.pridat_pojisteni, name='pridat_pojisteni'),
    path('detail/<int:person_id>/odstranit-pojisteni/<int:pojisteni_index>/', views.odstranit_pojisteni, name='odstranit_pojisteni'),
    path('detail/<int:person_id>/editovat-pojisteni/<int:pojisteni_index>/', views.editovat_pojisteni, name='editovat_pojisteni'),
]