from django.urls import path, include
from . import views

urlpatterns = [
  path('', views.index, name="index"),
  path('comments/', views.blog, name="comments"),
  path('accounts/', include('django.contrib.auth.urls')),
]
