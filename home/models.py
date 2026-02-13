from django.db import models

# Create your models here.

class employee(models.Model ):
    Name = models.CharField(max_length=100)
    # last_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='images')
    Email = models.EmailField( max_length=254,unique =True)
    phone = models.CharField(max_length=12 , blank= True)
    date_time_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.Name
