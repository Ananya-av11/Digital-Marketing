from django.db import models
from django.contrib.auth.models import User





class CustomeUser(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    age=models.IntegerField()
    address=models.CharField(max_length=100,default='aa')
    phone=models.CharField(max_length=10)
    image=models.ImageField(blank=True,upload_to='image/')
    status=models.IntegerField(default=0)   #   1->approve      2->disapprove
    usertype=models.IntegerField(default=0) #   2->client       3->TL       4->Executive
    



