from django.db import models

# This file contains the database tables (or models as Django calls them)

# Create a genre table separate from games since we want to be able to have consistent
# genres across all games. It also means editing a genre will change it for all games.
class Genre(models.Model):
    genre_id = models.AutoField(primary_key=True)
    genre_name = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = "Genre"
        ordering = ["genre_name"]

    def __str__(self):
        return self.genre_name

