from django.contrib import admin
from notes_blog.models import UserBlog, NotesBlog

# Register your models here.
admin.site.register(UserBlog)
admin.site.register(NotesBlog)
