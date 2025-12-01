from django.urls import path
from . import views

urlpatterns=[
    path('', views.lista, name='lista'),
    path('nuevo/', views.crear, name='crear'),
    path('cargar/<int:pk>/', views.cargar, name='cargar'),
    path('actualizar/<int:pk>/', views.actualizar, name='actualizar'),
    path('eliminar/<int:pk>/', views.eliminar, name='eliminar'),
]
