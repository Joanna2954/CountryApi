from django.db import models


class Country(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Place(models.Model):
    name = models.CharField(max_length=50)
    state = models.ForeignKey(Country, on_delete=models.DO_NOTHING)
    image = models.ImageField(upload_to='photo')

    def __str__(self):
        return self.name

