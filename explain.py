from django.db import connection

queries = {
    "report filter (game + skill)": (
        """
        EXPLAIN QUERY PLAN
        SELECT p.display_name, g.game_name, i.skill_level
        FROM Interest i JOIN Player p ON p.player_id = i.player_id
                        JOIN Game g ON g.game_id = i.game_id
        WHERE i.game_id = %s AND i.skill_level >= %s
        """,
        [1, 3],
    ),
    "interest list ordering": (
        """
        EXPLAIN QUERY PLAN
        SELECT i.interest_id, p.display_name, g.game_name AS game, i.skill_level, i.hours_per_week
        FROM Interest i JOIN Player p ON p.player_id = i.player_id
                        JOIN Game g ON g.game_id = i.game_id
        ORDER BY i.created_at DESC
        """,
        [],
    ),
}

for name, (sql, params) in queries.items():
    print("==", name)
    with connection.cursor() as cur:
        cur.execute(sql, params)
        for row in cur.fetchall():
            print("  ", row[3])