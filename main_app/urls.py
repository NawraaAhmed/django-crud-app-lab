from django.urls import path
from . import views

urlpatterns = [
   path('', views.homepage),
   path('perfumes/', views.perfume_list),
   path('perfumes/<int:perfume_id>/', views.perfume_detail),
   path('perfumes/create/', views.perfume_create),
   path('perfumes/<int:id>/edit/', views.perfume_update),
   path('perfumes/<int:id>/delete/', views.perfume_delete),
]
