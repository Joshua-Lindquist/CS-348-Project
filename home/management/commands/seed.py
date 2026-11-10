# Loads sample data for the demo

from django.core.management.base import BaseCommand
from django.db import transaction

from home.models import Genre, Game, Location, Player, Interest

GENRES = ["RPG", "Shooter", "Strategy", "Sports"]

GAMES = [  # Formatting: (name, platform, genre)
    ("Elden Ring", "PC", "RPG"), ("Baldur's Gate 3", "PC", "RPG"),
    ("Valorant", "PC", "Shooter"), ("Counter-Strike 2", "PC", "Shooter"),
    ("Civilization VI", "PC", "Strategy"), ("Age of Empires II", "PC", "Strategy"),
    ("Rocket League", "Console", "Sports"), ("EA FC 26", "Console", "Sports"),
]

LOCATIONS = [ # Formatting: (city, state)
    ("West Lafayette", "IN"), ("Indianapolis", "IN"), ("Chicago", "IL"),
    ("Lafayette", "IN"), ("Louisville", "KY")
]

PLAYERS = [  # Formatting: (display name, email, location index)
    ("Alex", "alex@example.com", 0), ("Bri", "bri@example.com", 0),
    ("Casey", "casey@example.com", 1), ("Drew", "drew@example.com", 1),
    ("Eli", "eli@example.com", 2), ("Fran", "fran@example.com", 2),
    ("Gus", "gus@example.com", 3), ("Hana", "hana@example.com", 3),
    ("Ivy", "ivy@example.com", 4), ("Jon", "jon@example.com", 0),
    ("Kai", "kai@example.com", 1), ("Lee", "lee@example.com", 2),
]

INTERESTS = [ # Formatting: (player index, game index, skill, hours per week)
    (0, 0, 4, 10), (0, 2, 3, 6), (1, 0, 2, 4), (1, 4, 5, 12), (2, 2, 4, 8),
    (2, 3, 3, 5), (3, 1, 5, 15), (3, 6, 2, 3), (4, 2, 1, 2), (4, 7, 4, 9),
    (5, 0, 3, 7), (5, 5, 4, 11), (6, 4, 2, 5), (6, 6, 5, 14), (7, 1, 3, 6),
    (7, 3, 4, 10), (8, 0, 5, 20), (8, 5, 1, 2), (9, 2, 5, 18), (9, 4, 3, 8),
    (10, 6, 4, 9), (10, 7, 2, 4), (11, 1, 4, 12), (11, 3, 2, 3), (2, 0, 3, 6),
]


class Command(BaseCommand):
    help = "Load sample genres, games, locations, players and interests."

    @transaction.atomic
    def handle(self, *args, **options):
        genres = {n: Genre.objects.get_or_create(genre_name=n)[0] for n in GENRES}
        games = [Game.objects.get_or_create(game_name=n, defaults={"platform": p, "genre": genres[g]})[0]
                 for n, p, g in GAMES]
        locs = [Location.objects.get_or_create(city=c, state=s)[0] for c, s in LOCATIONS]
        players = [Player.objects.get_or_create(email=e, defaults={"display_name": n, "location": locs[l]})[0]
                   for n, e, l in PLAYERS]
        for p, g, skill, hours in INTERESTS:
            Interest.objects.get_or_create(player=players[p], game=games[g],
                                           defaults={"skill_level": skill, "hours_per_week": hours})
        self.stdout.write(self.style.SUCCESS(
            f"Seeded: {Genre.objects.count()} genres, {Game.objects.count()} games, "
            f"{Location.objects.count()} locations, {Player.objects.count()} players, "
            f"{Interest.objects.count()} interests."))