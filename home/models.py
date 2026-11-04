from django.db import models

class Location(models.Model):
    locationName = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.locationName

class Item(models.Model):
    itemName = models.CharField(max_length=100)
    dateAdded = models.DateField(auto_now_add=True)
    itemLocation = models.ForeignKey(Location, on_delete=models.CASCADE)

    class Meta:
        ordering = ['id']
        indexes = [models.Index(fields=['itemLocation'])]

    def __str__(self):
        return self.itemName