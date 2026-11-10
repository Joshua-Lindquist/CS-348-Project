Game Finder

A way for people to list the games they play, their skill level, and how often they play to find other similar players in the area. Players are able to search the databases by game, genre, location, skill, and hours played per week.

This project was built using Django and Python and runs raw SQL queries to read and write from the database.

Database Schema:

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

To be updated
