from django.shortcuts import render
from .models import UserBlog
#from django.contrib.auth.decorators import login_required

def index(request):
  return render(request, 'index.html')

#@login_required # Proximamente
def blog(request):
  users = UserBlog.objects.prefetch_related("notes").all()
  return render(request, "comments.html", {"users": users})
