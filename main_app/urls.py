from django.urls import path
from . import views

urlpatterns = [
   path('', views.homepage),

   # perfumes URLs
   path('perfumes/', views.perfume_list),
   path('perfumes/<int:id>/', views.perfume_detail),
   path('perfumes/create/', views.perfume_create),
   path('perfumes/<int:id>/edit/', views.perfume_update),
   path('perfumes/<int:id>/delete/', views.perfume_delete),

   # reviews URLs
   path('perfumes/<int:id>/reviews/create/', views.review_create),
   path('reviews/<int:id>/edit/', views.review_update),
   path('reviews/<int:id>/delete/', views.review_delete),

   # auth URLs
   path('auth/signup/', views.SignUpView.as_view()),
]
