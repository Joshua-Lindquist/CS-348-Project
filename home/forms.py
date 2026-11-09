# Django Forms allow users to interact with a web page and send data to the backend
from django import forms

from .models import Player, Game

class InterestForm(forms.Form):
    player = forms.ModelChoiceField(queryset=Player.objects.all())
    game = forms.ModelChoiceField(queryset=Game.objects.all())
    skill_level = forms.IntegerField(min_value=1, max_value=5)
    hours_per_week = forms.IntegerField(min_value=0, max_value=168)