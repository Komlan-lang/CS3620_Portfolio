
from django.db import models


# Hobby Model
class Hobby(models.Model):

    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(
        max_length=500,
        default="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQS1DLndhpTUTqVLm9-x1sOttzKLk41ElqY_LM8GkEgKg&s=10"
    )

    def __str__(self):
        return self.name


# Portfolio Model
class Portfolio(models.Model):

    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(
        max_length=500,
        default="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSpcxDPxGQBFAd2NiKRZQfHEI0b3Dpi1FUqfrYHiGtVqw&s"
    )
    github_url = models.URLField(
        max_length=500,
        blank=True
    )

    def __str__(self):
        return self.name


# Contact Model
class Contact(models.Model):

    name = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name
