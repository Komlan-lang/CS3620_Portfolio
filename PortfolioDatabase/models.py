from django.db import models

# Create your models here.
class Hobby(models.Model):

    def __str__(self):
            return self.name


    name = models.CharField(max_length=200)
    description = models.CharField(max_length=1000)




# Create another models here.
class Portfolio(models.Model):

    def __str__(self):
        return self.name

    name = models.CharField(max_length=200)
    description = models.CharField(max_length=1000)

  

