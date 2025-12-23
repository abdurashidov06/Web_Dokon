from account.models import CustomUser
from django.db import models


class Customer(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    username=models.CharField(max_length=100,)
    full_name=models.CharField(max_length=100,blank=True,null=True)
    phone=models.TextField(blank=True,null=True)
    email=models.EmailField(max_length=100,blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
