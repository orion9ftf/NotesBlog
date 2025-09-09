from django.shortcuts import render
from .models import UserBlog

def index(request):
  return render(request, 'index.html')

def blog(request):
  users = UserBlog.objects.prefetch_related("notes").all()
  return render(request, "comments.html", {"users": users})
