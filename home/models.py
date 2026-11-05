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

# Game table uses genre_id as a foreign key (and makes sure deletion of a genre doesn't mess up the game)
class Game(models.Model):
    game_id = models.AutoField(primary_key=True)
    game_name = models.CharField(max_length=100, unique=True)
    platform = models.CharField(max_length=50, blank=True)
    genre = models.ForeignKey(Genre, on_delete=models.PROTECT, db_column="genre_id")
 
    class Meta:
        db_table = "Game"
        ordering = ["name"]
 
    def __str__(self):
        return self.name
 
# Locations use unique city-state pairs
class Location(models.Model):
    location_id = models.AutoField(primary_key=True)
    city = models.CharField(max_length=80)
    state = models.CharField(max_length=2)
 
    class Meta:
        db_table = "Location"
        ordering = ["state", "city"]
        constraints = [models.UniqueConstraint(fields=["city", "state"], name="uniq_city_state")]
 
    def __str__(self):
        return f"{self.city}, {self.state}"
 
# Unique player identification
class Player(models.Model):
    player_id = models.AutoField(primary_key=True)
    display_name = models.CharField(max_length=60)
    email = models.EmailField(unique=True)
    location = models.ForeignKey(Location, on_delete=models.PROTECT, db_column="location_id")
 
    class Meta:
        db_table = "Player"
        ordering = ["display_name"]
 
    def __str__(self):
        return self.display_name

