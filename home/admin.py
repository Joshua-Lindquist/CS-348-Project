from django.contrib import admin
from .models import Genre, Game, Location, Player, Interest

admin.site.register(Genre)
admin.site.register(Game)
admin.site.register(Location)
admin.site.register(Player)
admin.site.register(Interest)