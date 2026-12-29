# Research

The first original is Blast It by Entex, number 6015, of 1980. The second is
Break Up by Tomy, number 7604, of 1979. We found no manual for either.
Pictures show the cases and the box, and notes of the MAME project tell every
light, button and switch. So the look and the controls are known, and some
rules are our guesses.

## Sources

Read in December 2026:

- **Pictures:** [Blast It](http://www.handheldmuseum.com/Entex/BlastIt.htm)
  and [Break Up](http://www.handheldmuseum.com/Tomy/BreakUp.htm) at the
  Handheld Museum
- **Lights and switches:** the layouts of [Blast
  It](https://github.com/mamedev/mame/blob/master/src/mame/layout/blastit.lay)
  and [Break
  Up](https://github.com/mamedev/mame/blob/master/src/mame/layout/tbreakup.lay)
  in MAME, in the public domain, and the notes there. No program code was
  used.
- **A game of the same time:** the manual of [Mini-Vid Break
  Free](https://archive.org/details/manuals-handheld-games-Mego-MiniVidBreakfree),
  which has five tries and one point for a brick

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Blast It, lights | 7 by 7: bars at the top and the bottom, small round lights between; a score of three digits | MAME, picture |
| Blast It, controls | left, right and up; a switch for AM and PRO | MAME, picture |
| Blast It, play | two skill levels, and it gets harder as you go on | box |
| Break Up, lights | three rows of eight bricks, 22 round lights for the ball, two digits | MAME |
| Break Up, controls | HIT and BALL; switches for 3 or 5 balls and for PRO 1 and 2 | MAME, picture |
| Break Up, speed | PRO 2 runs 1.54 times as fast | MAME |
| Break Up, lines | the ball is hit at the red line, and is out below it | picture |

## Guesses and choices

- Blast It: five balls, the points of the rows (1, 2 and 3), the speed, and
  how a moving paddle turns the ball.
- Blast It: that the Up button serves.
- Break Up: that the moment of the press chooses the column. There is no other
  control, and the lights of the ball make eight straight ways.
- Break Up: one point for each brick, and the end at 99.
- The notes of the beeper.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- Tones that tell where the ball will land, and where your paddle is
- Spoken places, bricks and scores
- The Tempo, and a paddle that goes until you stop it

The ball moves from square to square: first sideways, then up or down. So it
can break two bricks in one step, and never jumps over one.

Missing a ball costs one. A wall that is gone gives a new one, and the ball is
served again.

In the new games a brick gives 1 to 5 points, more in higher rows. A cleared
wall gives 10, or 20 in the endless game.

If a ball bounces between steel bricks for 160 steps, its way changes a
little.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
