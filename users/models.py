from PIL import Image
from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    image = models.ImageField(default='user.png',upload_to='profile_pics')

    def __str__(self):
        return f"{self.user.username} - Image"
    
    def save(self,*args, **kwargs):
        super().save(*args,**kwargs)
    
        img = Image.open(self.image.path)

        if img.height > 300 and img.width > 300:
            output_size = (300,300)
            img.thumbnail(output_size)
            img.save(self.image.path)

class Follows(models.Model):
    follower = models.ForeignKey(User,on_delete=models.CASCADE,related_name='following')
    following = models.ForeignKey(User,on_delete=models.CASCADE,related_name='followers')

    class Meta:
        unique_together = ("follower","following")

    def __str__(self):
        return f"{self.follower} follows {self.following}"