from django.urls import path
from mon_application import views

urlpatterns = [
    path('', views.home, name='home'),
    path('etablissements/', views.etablissement_list, name='etablissement_list'),
    path('details_etablissement/<int:id>/', views.detail_etablissement, name='detail_etablissement'),
    path('creer_etablissement/', views.creer_etablissement, name='creer_etablissement'),
    path('carte/', views.carte, name='carte'),
    path('donnees_etablissements/', views.donnees_etablissements, name='donnees_etablissements'),
    path('donnees_communes/', views.donnees_communes, name='donnees_communes'),
]