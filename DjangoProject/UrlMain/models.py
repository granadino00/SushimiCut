from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Url(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    full_cul_url = models.URLField(max_length=20, null=True, blank=True)
    surlkey = models.CharField(max_length=200, unique=True)
    url = models.URLField()
    created = models.DateTimeField(auto_now_add=True)
    changed = models.DateTimeField(auto_now=True)
    count = models.IntegerField(default=0)
    def __str__(self):
        return self.shorturlkey