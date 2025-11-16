from django.db import models


class Profile(models.Model):
    name=models.CharField(max_length=70)
    email=models.EmailField(max_length=200)
    city=models.CharField(max_length=70)
    roll=models.IntegerField()
    comment=models.CharField(max_length=70,default='no')