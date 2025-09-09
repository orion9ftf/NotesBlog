from django.db import models

class UserBlog(models.Model):
    name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    age = models.IntegerField()

    def __str__(self):
        return f"{self.name} {self.last_name}"

class NotesBlog(models.Model):
    description = models.CharField(max_length=700)
    user_blog = models.ForeignKey(UserBlog, on_delete=models.CASCADE, related_name="notes")

    def __str__(self):
        return f"Nota de {self.user_blog.name}: {self.description[:30]}..."
