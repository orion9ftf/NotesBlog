from django.contrib import admin
from django.urls import path, include
#from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('notes_blog.urls')),  
    #path('comments/', views.blog, name="comments"),
    path('accounts/', include('django.contrib.auth.urls')),
]
