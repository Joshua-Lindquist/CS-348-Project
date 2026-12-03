from django.core.validators import MaxValueValidator, MinValueValidator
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
        ordering = ["game_name"]
 
    def __str__(self):
        return self.game_name
 
# Locations use unique city-state pairs and players are matched by location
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
 
# Unique player identification for someone who wants to play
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

# This is a junction for players and games, which helps determine which players have similar interests
class Interest(models.Model):
    interest_id = models.AutoField(primary_key=True)

    # Deleting a player/game removes the corresponding interests
    player = models.ForeignKey(Player, on_delete=models.CASCADE, db_column="player_id")
    game = models.ForeignKey(Game, on_delete=models.CASCADE, db_column="game_id")

    # Max and Min validators limit what the inputs can be
    skill_level = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    hours_per_week = models.PositiveSmallIntegerField(validators=[MaxValueValidator(168)])
    created_at = models.DateTimeField(auto_now_add=True) # Automatically sets field to the current time/date
 
    class Meta:
        db_table = "Interest"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["player", "game"], name="uniq_player_game"),
            models.CheckConstraint(condition=models.Q(skill_level__gte=1, skill_level__lte=5), name="skill_level_1_to_5",)
        ]

        indexes = [
            models.Index(fields=["game", "skill_level"], name="game_skill_idx"),
            models.Index(fields=["created_at"], name="created_at_idx"),
        ]
 
    def __str__(self):
        return f"{self.player} - {self.game}"