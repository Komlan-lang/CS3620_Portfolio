from django.db import models

# Create Hobby models here.
class Hobby(models.Model):

    def __str__(self):
            return self.name


    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(max_length=500, default="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQS1DLndhpTUTqVLm9-x1sOttzKLk41ElqY_LM8GkEgKg&s=10")




# Create Portfolio models here.
class Portfolio(models.Model):

    def __str__(self):
        return self.name

    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(max_length=500, default="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSpcxDPxGQBFAd2NiKRZQfHEI0b3Dpi1FUqfrYHiGtVqw&s")

  

# Create Contact models here.
class Contact(models.Model):
     name = models.CharField(max_length=200)
     email = models.EmailField()
     message = models.TextField()


     def __str__(self):
          return self.name


     