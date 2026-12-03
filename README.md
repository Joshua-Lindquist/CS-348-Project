# Game Finder

A way for people to list the games they play, their skill level, and how often they play to find other similar players in the area. Players are able to search the databases by game, genre, location, skill, and hours played per week.

This project was built using Django and Python and runs raw SQL queries to read and write from the database.

## Setup and How to Run:

Run the following commands in the terminal in order:
```powershell
pip install django djangorestframework
python manage.py migrate
python manage.py seed        # loads the sample data (genres, games, locations, players, interests)
python manage.py runserver
```
Then open http://127.0.0.1:8000/ to view the webpages.

You will be met with the home page, but there are also two important pages you can view:
- /interests/ - A list of interests (create, edit, delete). This is the CRUD table.
- /report/ - Find players using a filterable report (game, genre, skill range, hours range, locations).

## Database Schema:

```sql
CREATE TABLE Genre(
  genre_id integer PRIMARY KEY,
  genre_name text -- unique
);
-- genre is the category of a game (e.g., RPG, Shooter)

CREATE TABLE Game(
  game_id integer PRIMARY KEY,
  game_name text, -- unique
  platform text, -- e.g., PC, Console (may be blank)
  genre_id integer -- foreign key to Genre.genre_id
);
-- game is a video game that players can be interested in

CREATE TABLE Location(
  location_id integer PRIMARY KEY,
  city text,
  state text -- 2-letter state code; (city, state) is unique
);
-- location is the city and state where a player is based

CREATE TABLE Player(
  player_id integer PRIMARY KEY,
  display_name text,
  email text, -- unique
  location_id integer -- foreign key to Location.location_id
);
-- player is someone who wants to play games with others

CREATE TABLE Interest(
  interest_id integer PRIMARY KEY,
  player_id integer, -- foreign key to Player.player_id
  game_id integer, -- foreign key to Game.game_id
  skill_level integer, -- 1 to 5
  hours_per_week integer, -- 0 to 168
  created_at text -- date and time the interest was added
);
-- interest says a player plays a game; (player_id, game_id) is unique
-- junction table between Player and Game (many-to-many)
```

## Indexes

SQLite/Django automatically create indexes for primary keys, foreign keys, columns with the 'UNIQUE' modifier, and the '(player_id, game_id)' unique constraint for this project. In addition to these indexes, I made two new ones on interest:
- 'game_skill_idx' to support the query that filters by a game and skill range
- 'created_at_idx' to support the query that gets the interest list so it no longer needs to have a separate sort step each time when run<br>
These changes made it so the 'Report' filter uses 'game_skill_idx' rather than automatically using 'game_id' and the 'Interest' list no longer uses a temp B-tree.

## Transactions

All writes occur inside of 'transaction.atomic()' which means that if something goes wrong, we can roll the changes back.<br>
SQLite only allows one writer at a time, which means it is effectively serializable (and since this works for the scale of the project, I haven't changed the isolation level).<br>
I also prevent duplicate inserts in the database, not in the application, which means simultaneous requests will not both succeed.

## AI Usage

Most of the project was completed myself, but I did use Claude some:
- All HTML files in the '/home/templates' folder except for 'home_page.html'. While I came up with what pages the app would have and how a user would interact and navigate between each one, since the project was not focused on the frontend, I let Claude make the page styling. I made sure to carefully review the files it gave back and made some slight tweaks to better fit Django's capabilities before using them in the project.
- Test data in '/home/management/commands/seed.py'. I came up with the database schema and had Claude come up with some sample data to use during testing and the demo.
- The file '/explain.py' was made by Claude to let me show the before and after of my indexing changes (i.e. what Django used automatically vs. after I made 'game_skill_idx' and 'created_at_idx'.
- I also used Claude to help with debugging and error checking as well as ensuring all parts of my project met the requirements of the rubric.

## Other Resources

- Django Documentation (primarily with views, models, and indexes): https://docs.djangoproject.com/en/6.1/
- Django Rest Framework Documentation (for 'views.py'): https://www.django-rest-framework.org/
- FreeCodeCamp.org Python/Django Framework Video: https://www.youtube.com/watch?v=cI3FOYIMSYE
- Markdown Basic Syntax (for this README): https://www.markdownguide.org/basic-syntax/
