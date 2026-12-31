# LED Brick Bounce

Ball and bricks for blind and sighted players. The original games play like
two handhelds. Blast It by Entex, of 1980, has a small paddle under three rows
of bricks. Break Up by Tomy, of 1979, has just one button, and the moment of
your press decides where the ball goes. You can play both entirely by ear, and
both kinds of player play the same game by the same rules.

The extended games have a larger field, new walls, moving walls, two balls,
and practice.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-brick-bounce/releases/latest) and run
it. You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none. Stereo headphones are best, but one ear or
one speaker is enough.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

### The original game

This plays like Blast It by Entex of 1980. Three rows of seven bricks hang at
the top, and a small paddle runs at the bottom.

Space serves the ball. It breaks each brick that it touches and bounces back.
Get under it with Left and Right Arrow. If you miss it, the ball is lost. You
have five.

Blind players hear a falling tone when the ball turns down: it ends at the
note of the column where the ball will land, low on the left and high on the
right. Your steps beep with the note of your own column, and a bell rings when
you are in the right place.

If your paddle moves when it hits, the ball changes its way. That helps to
reach the last bricks.

Bricks give 1 point in the low row, then 2 and 3. The ball gets faster with
more hits, and with each new wall. PRO is faster than AM.

The option Tempo makes everything slower. Such a game does not count for the
high scores.

| Key | What it does |
|---|---|
| Left and Right Arrow | Move the paddle; hold it to go on |
| Space, Enter or Up Arrow | Serve |
| Down Arrow | Stop the paddle, if it goes until stopped |
| W | Where the paddle and the ball are |
| S | The score, and how many balls are left |
| B | The bricks, row by row |

### One button

This plays like Break Up by Tomy of 1979. There are three rows of eight
bricks, and no paddle that runs. The ball always comes back to one red line.

Space serves the ball. When it comes down to the line, press Space again to
hit it. If you are late, the ball is out. If you are too early, you hit the
air and must wait a moment.

Blind players hear ticks that rise while the ball comes. At the high beep you
can hit. You have 0.3 seconds, or 0.2 with PRO 2.

The moment of your press decides where the ball goes: each of the eight
columns has its own part of that time. So listen to the note of the brick and
learn your rhythm.

Each brick is a point. If a column is empty, the ball goes through and bounces
behind the wall, where it breaks more bricks. You have three or five balls.
The display goes to 99.

| Key | What it does |
|---|---|
| Space, Enter or an arrow | Serve, and hit the ball |
| W | Where the ball is |
| S | The score, and how many balls are left |
| B | The bricks, column by column |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original games

- **The original game:** the paddle of 1980
- **One button:** the button of 1979

Options:

- **Skill:** AM or PRO 1; PRO or PRO 2. At first AM or PRO 1. In the
  originals: AM and PRO of the paddle game, or PRO 1 and PRO 2 of the button
  game.
- **Balls:** 3; 5. At first 5. In the originals: three or five.
- **Tempo:** as the handheld; slower; half. At first as the handheld. In the
  originals: slower games do not count for the high scores.
- **Paddle keys:** press or hold; go until stopped. At first press or hold.
  Press or hold an arrow, or let the paddle go until you press the arrow again
  or Down. Then no key has to be held.

### The extended games

- **Stages:** one wall after the other
- **Moving wall:** the rows run to the left and right
- **Endless:** new rows push down
- **Two balls:** two at once

Options:

- **Ball speed:** slow; regular; fast. At first regular. In the new games.
- **Paddle width:** wide; regular; narrow. At first regular. Five, three or
  one column.
- **Bricks:** all soft; some hard; hard and steel. At first all soft. Hard
  ones need two hits, steel never breaks.
- **Gifts:** on or off. At first off. Some bricks give a wide paddle, a slow
  ball or another ball.
- **Wall pattern:** by chance; 1; 2; 3; 4; 5; 6; 7; 8; 9. At first by chance.
  A number always gives the same walls.
- **Paddle keys:** press or hold; go until stopped. At first press or hold.
  Press or hold an arrow, or let the paddle go until you press the arrow again
  or Down. Then no key has to be held.
- **Practice:** Catch; Where will it land.

## How to play the extended games

Brick Bounce has eleven columns, a wider paddle and new walls. Space serves.
Left and Right Arrow move the paddle.

You hear where the ball will land, as in the original: a falling tone that
ends at the note of the column. Your steps beep with the note of your place,
and a bell rings when the paddle covers the ball's place.

Where the ball hits the paddle matters. The ends send it to their side, and
the middle lets it go on. The narrow paddle turns the ball when it moves.

Stages: clear a wall for ten points more, and the next one comes. In Moving
wall the rows run to the left and right. In Endless a new row pushes the
others down after each six hits; if they come too low, the game ends. Two
balls fly at once in the game of that name, and the second one buzzes.

Bricks in higher rows give more points. Hard bricks need two hits, and steel
never breaks. With gifts, a brick may give a wide paddle, a slow ball or
another ball. A wall pattern with a number is always the same.

Catch only drops balls, ten of them. In Where will it land, the ball stands
still: W tells its place and its way. Go to the column where it will land and
press Space.

## Practice

Practice is in Options, when Game type is extended.

- **Catch:** ten balls fall, and there are no bricks
- **Where will it land:** eight questions, without any hurry

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game, Stages, Moving wall, Endless, Two balls, Catch

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Move the paddle; hold it to go on. |
| Directional pad or left stick, up | Serve. |
| Directional pad or left stick, down | Stop the paddle, if it goes until stopped. |
| A | Serve. |
| X | Where the paddle and the ball are. |
| Y | The bricks, row by row. |
| Right bumper | The score, and how many balls are left. |

### One button

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Serve, and hit the ball. |
| A | Serve, and hit the ball. |
| X | Where the ball is. |
| Y | The bricks, column by column. |
| Right bumper | The score, and how many balls are left. |

### The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go to the column where it will land. |
| A | Here it lands. After the game: go on. |
| X | Where the ball and you are. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Brick
Bounce`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game, and three
ticks count you in when you go on.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDBrickBounceSetup-<version>.exe` with Inno Setup 6. If Inno
Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `field.py`: how the ball flies, and the walls
- `classic.py`: the two handhelds
- `game.py`: the new games and practice
- `handheld.py`: keys, words and sounds of the originals
- `tables.py`: keys, words and sounds of the new games
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Brick Bounce is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Entex or Tomy, and contains
no part of their programs, manuals, recordings or artwork.
