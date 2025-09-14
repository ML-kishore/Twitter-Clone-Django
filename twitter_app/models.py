from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Tweets(models.Model):
    author = models.ForeignKey(User,on_delete=models.CASCADE,null=False)
    content = models.CharField(max_length=250)
    likes = models.ManyToManyField(User,related_name="liked_tweets",blank=True)
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author.username} : {self.content[:30]}"
    
    def total_likes(self):
        return self.likes.count()
    









    