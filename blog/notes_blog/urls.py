from django.urls import path
from . import views

urlpatterns = [
  path('', views.index, name="index"),
  path('comments/', views.blog, name="comments")
]
