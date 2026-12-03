from django.db import connection, transaction, IntegrityError
from django.shortcuts import render, redirect
from django.utils import timezone
from django.http import Http404

from .forms import InterestForm
from .models import Game, Genre, Location

def home_page(request):
    return render(request, 'home_page.html')

def dict_rows(cursor):
    cols = [c[0] for c in cursor.description]
    return [dict(zip(cols, row)) for row in cursor.fetchall()]

def get_interest(pk):
    with connection.cursor() as cur:
        cur.execute("""
            SELECT i.interest_id, i.player_id, i.game_id, p.display_name, g.game_name AS game, i.skill_level, i.hours_per_week
            FROM Interest i JOIN Player p ON p.player_id = i.player_id
                            JOIN Game g ON g.game_id = i.game_id
            WHERE i.interest_id = %s
        """, [pk])
        rows = dict_rows(cur)
    return rows[0] if rows else None

def interest_create(request):
    form = InterestForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        d = form.cleaned_data
        try:
            with transaction.atomic():
                with connection.cursor() as cur:
                    cur.execute("INSERT INTO Interest (player_id, game_id, skill_level, hours_per_week, created_at) VALUES (%s, %s, %s, %s, %s)",
                                [d['player'].pk, d['game'].pk, d['skill_level'], d['hours_per_week'], timezone.now()])
            return redirect('interest_list')
        except IntegrityError:
            form.add_error(None, "That player already has this game listed.")

    return render(request, 'interest_form.html', {'form': form, 'mode': 'Add'})

def interest_edit(request, pk):
    row = get_interest(pk)
    if row is None:
        raise Http404
    
    initial = {'player': row['player_id'], 'game': row['game_id'], 'skill_level': row['skill_level'], 'hours_per_week': row['hours_per_week']}
    form = InterestForm(request.POST or None, initial=initial)
    if request.method == 'POST' and form.is_valid():
        d = form.cleaned_data
        try:
            with transaction.atomic():
                with connection.cursor() as cur:
                    cur.execute("""
                        UPDATE Interest SET player_id = %s, game_id = %s, skill_level = %s, hours_per_week = %s
                        WHERE interest_id = %s 
                    """, [d['player'].pk, d['game'].pk, d['skill_level'], d['hours_per_week'], pk])
            return redirect('interest_list')
        except IntegrityError:
            form.add_error(None, "That player already has this game listed.")

    return render(request, 'interest_form.html', {'form': form, 'mode': 'Edit'})

def interest_delete(request, pk):
    row = get_interest(pk)
    if row is None:
        raise Http404
    
    if request.method == 'POST':
        with transaction.atomic():
            with connection.cursor() as cur:
                cur.execute("DELETE FROM Interest WHERE interest_id = %s", [pk])
        return redirect('interest_list')
    
    return render(request, 'interest_confirm_delete.html', {'interest': row})

def interest_list(request):
    with connection.cursor() as cur:
        cur.execute("""
            SELECT i.interest_id, p.display_name, g.game_name AS game, i.skill_level, i.hours_per_week
            FROM Interest i JOIN Player p ON p.player_id = i.player_id
                            JOIN Game g ON g.game_id = i.game_id
            ORDER BY i.created_at DESC
        """)
        rows = dict_rows(cur)

    return render(request, 'interest_list.html', {'interests': rows})

def report(request):
    g = request.GET
    where, params = [], []

    if g.get('game'):
        where.append("i.game_id = %s")
        params.append(g['game'])

    if g.get('genre'):
        where.append("gn.genre_id = %s")
        params.append(g['genre'])

    locs = g.getlist('location')
    if locs:
        where.append("l.location_id IN (%s)" % ",".join(["%s"] * len(locs)))
        params += locs

    if g.get('min_skill') and g.get('min_skill').isdigit():
        where.append("i.skill_level >= %s")
        params.append(g['min_skill'])

    if g.get('max_skill') and g.get('max_skill').isdigit():
        where.append("i.skill_level <= %s")
        params.append(g['max_skill'])

    if g.get('min_hours') and g.get('min_hours').isdigit():
        where.append("i.hours_per_week >= %s")
        params.append(g['min_hours'])

    if g.get('max_hours') and g.get('max_hours').isdigit():
        where.append("i.hours_per_week <= %s")
        params.append(g['max_hours'])

    clause = ("WHERE " + " AND ".join(where)) if where else ""
    base = """
                FROM Interest i JOIN Player p ON p.player_id = i.player_id
                                JOIN Game g ON g.game_id = i.game_id
                                JOIN Genre gn  ON gn.genre_id = g.genre_id
                                JOIN Location l ON l.location_id = p.location_id 
            """

    with transaction.atomic():
        with connection.cursor() as cur:
            cur.execute("SELECT p.display_name, p.email, l.city, l.state, g.game_name AS game, gn.genre_name AS genre, i.skill_level, i.hours_per_week" + base + clause + " ORDER BY g.game_name, p.display_name", params)
            results = dict_rows(cur)

            cur.execute("SELECT COUNT(*) AS players, AVG(i.skill_level) AS avg_skill, AVG(i.hours_per_week) AS avg_hours " + base + clause, params)
            stats = dict_rows(cur)[0]

            cur.execute("SELECT g.game_name AS game, COUNT(*) AS players " + base + clause + " GROUP BY g.game_name ORDER BY players DESC", params)
            per_game = dict_rows(cur)

    return render(request, 'report.html', {
        'results': results, 'stats': stats, 'per_game': per_game,
        'games': Game.objects.all(), 'genres': Genre.objects.all(),
        'locations': Location.objects.all(),
        'selected_locations': request.GET.getlist('location')
    })