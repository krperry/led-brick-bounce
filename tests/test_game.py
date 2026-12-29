"""The ball, both handhelds, the new games, and all of it with keys."""
import pygame
import pytest
from helpers import make_app, run_for

from classic import DEAD, FLY, LIGHTS, PRO, SERVE, STEP, WAYS, Blast, \
    OneButton
from field import STEEL, Ball, Field, wall
from game import COLUMNS, ROWS, SPEEDS, WIDTHS, Bounce, Guess
from main import App
from players import OVER

KINDS = ("stages", "moving", "endless", "two")


# ---- how the ball flies ----------------------------------------------------
def path(field, ball, steps):
    places = []
    for _ in range(steps):
        field.advance(ball)
        places.append((ball.x, ball.y))
    return places


def test_the_ball_bounces_off_all_edges():
    field = Field(5, 8)
    assert path(field, Ball(3, 5, 2, False), 6) == [
        (4, 4), (3, 3), (2, 2), (1, 1), (0, 0), (1, 1)]
    ball = Ball(2, 1, 1, False)                  # one column in two rows
    assert path(field, ball, 4) == [(2, 0), (3, 1), (3, 2), (4, 3)]


def test_a_brick_turns_the_ball_back():
    field = Field(5, 8)
    field.bricks = {(2, 2): 1}
    ball = Ball(2, 4, 0, False)
    assert field.advance(ball) == []
    assert field.advance(ball) == [("brick", 2, 2)]
    assert ball.down and not field.bricks


def test_two_bricks_in_one_step_sideways_first():
    field = Field(5, 8)
    field.bricks = {(3, 3): 1, (2, 2): 1}
    ball = Ball(2, 3, 2, False)
    assert field.advance(ball) == [("brick", 3, 3), ("brick", 2, 2)]
    assert ball.down and ball.slant == -2


def test_hard_bricks_and_steel():
    field = Field(5, 8)
    field.bricks = {(2, 2): 2}
    assert field.strike((2, 2)) == ("crack", 2, 2)
    assert field.strike((2, 2)) == ("brick", 2, 2)
    field.bricks = {(2, 2): STEEL}
    for _ in range(5):
        assert field.strike((2, 2))[0] == "steel"


def test_the_ball_is_never_inside_a_brick_or_jumps():
    for seed in range(20):
        field = Field(COLUMNS, ROWS)
        field.bricks = wall(seed, 5, COLUMNS, 1, 5, "steel")
        ball = Ball(seed % COLUMNS, ROWS - 2, (-2, -1, 1, 2)[seed % 4],
                    False)
        for _ in range(400):
            x, y = ball.x, ball.y
            for kind, *_ in field.advance(ball):
                if kind == "paddle":
                    ball.down = False
            assert (ball.x, ball.y) not in field.bricks
            assert abs(ball.x - x) <= 1 and abs(ball.y - y) <= 1
            assert 0 <= ball.x < COLUMNS and 0 <= ball.y < ROWS - 1


def test_the_landing_is_told_right():
    for seed in range(40):
        field = Field(COLUMNS, ROWS)
        field.bricks = wall(seed, 3, COLUMNS, 1, 5)
        ball = Ball(seed % COLUMNS, 0, (-2, -1, 1, 2)[seed % 4], True)
        field.bricks.pop((ball.x, 0), None)
        goal, steps = field.landing(ball)
        for _ in range(steps):
            found = field.advance(ball)
        assert ("paddle", goal, ROWS - 1) in found


def test_walls():
    for kind in ("plain", "hard", "steel"):
        for seed in range(30):
            bricks = wall(seed, 4, COLUMNS, 1, 5, kind)
            assert bricks == wall(seed, 4, COLUMNS, 1, 5, kind)
            assert all(bricks.get((COLUMNS - 1 - c, r)) == hits
                       for (c, r), hits in bricks.items())
            assert 20 <= len(bricks) <= 48
            assert sum(h == STEEL for h in bricks.values()) <= 4
            assert (max(bricks.values()) == 1) == (kind == "plain") or \
                kind != "plain"
    assert wall(1, 1, COLUMNS, 1, 5) != wall(1, 2, COLUMNS, 1, 5)


# ---- the paddle of 1980 ----------------------------------------------------
def follow(game, seconds=60.0, wiggle=True):
    """A player who runs to where the ball will land."""
    for i in range(int(seconds * 100)):
        if game.state == OVER:
            return
        game.serve()
        balls = game.flying if hasattr(game, "flying") else [game.ball]
        goals = [(b.y, b.goal) for b in balls if b and b.goal >= 0]
        if goals and i % 9 == 0:
            goal = max(goals)[1]
            # sometimes from the side, so that the ball changes its way
            if wiggle and game.width > 1 and game.hits % 3 == 0:
                goal += 1 if goal < game.columns // 2 else -1
            if game.center != goal:
                game.go(1 if goal > game.center else -1)
                game.halt()
        game.update(0.01)


@pytest.mark.parametrize("skill", STEP)
def test_a_player_who_follows_clears_walls(skill):
    game = Blast(skill, 5)
    follow(game, 240)
    assert game.walls >= 1 and game.score >= 42


def test_nobody_moves_and_five_balls_are_lost():
    game = Blast("AM", 1)
    for _ in range(3000):
        game.serve()
        game.update(0.1)
    assert game.state == OVER and game.balls == 0
    assert game.events[-1] == ("game over", game.score)


def test_the_points_of_the_rows():
    game = Blast("AM", 1)
    game.serve()
    game.ball = Ball(3, 3, 0, False)
    game.fly()
    assert game.score == 1 and (3, 2) not in game.field.bricks
    game.field.bricks = {(3, 0): 1, (0, 0): 1}
    game.ball = Ball(3, 1, 0, False)
    game.fly()
    assert game.score == 4


def test_the_paddle_steps_goes_on_and_stops():
    game = Blast("AM", 1)
    game.go(-1)
    assert game.paddle == 2
    game.halt(-1)
    game.update(1)
    assert game.paddle == 2                      # one press, one step
    game.go(1)
    game.update(1)
    assert game.paddle == 6 and not game.way     # held to the end
    game = Blast("AM", 1, slides=True)
    game.go(-1)
    game.halt(-1)                                # letting go does nothing
    game.update(0.25)
    assert game.paddle == 1
    game.go(-1)                                  # the second press stops
    game.update(1)
    assert game.paddle == 1


def test_a_moving_paddle_turns_the_ball():
    game = Blast("AM", 1)
    game.serve()
    for slant, way, new in ((2, 1, 2), (2, -1, 0), (0, -1, -2)):
        game.ball = Ball(3, 5, slant, True)
        game.paddle = 3
        game.since, game.last_way = 0.1, way
        game.at_paddle(3)
        assert game.ball.slant == new
    game.ball.slant, game.since = 2, 5.0
    game.at_paddle(3)
    assert game.ball.slant == 2


def test_the_same_presses_give_the_same_game():
    scores = []
    for share in (0.01, 0.07):                   # other time slices
        game = Blast("PRO", 8)
        game.serve()
        for _ in range(8):
            game.go(1)
            game.halt()
            for _ in range(round(0.7 / share)):
                game.update(share)
        scores.append((game.score, game.balls, game.paddle))
    assert scores[0] == scores[1]


# ---- one button ------------------------------------------------------------
def test_the_ways_reach_all_columns():
    assert len(WAYS) == 8
    for column, way in enumerate(WAYS):
        x, y = LIGHTS[way[-1]]
        assert y < 61 and abs(x - (11 + 3 * column)) < 8
        heights = [LIGHTS[name][1] for name in way]
        assert heights == sorted(heights, reverse=True)
    used = {name for way in WAYS for name in way}
    assert used | {"hit", "out", "top0", "top1", "top2", "top3"} == set(
        LIGHTS)


def until(game, ready, seconds=30):
    for _ in range(int(seconds * 100)):
        if ready():
            return
        game.update(0.01)
    raise AssertionError("it never came")


@pytest.mark.parametrize("skill", PRO)
def test_the_moment_of_the_press_decides_the_column(skill):
    for part in range(8):
        game = OneButton(skill, 3)
        game.serve()
        until(game, lambda: game.window >= part / 8 + 0.01)
        assert game.hit() and game.way == part


def test_too_early_and_too_late():
    game = OneButton("PRO 1", 3)
    game.serve()
    assert not game.hit() and ("air",) in game.events
    until(game, lambda: game.state == DEAD)
    assert game.balls == 2
    until(game, lambda: game.state == SERVE)
    assert ("missed", 2) in game.events


def test_a_whole_wall_and_the_way_behind_it():
    game = OneButton("PRO 1", 6)
    seen = 0
    for i in range(60000):
        if game.state == OVER:
            break
        game.serve()
        seen += game.behind
        if game.window >= (i % 7) / 8:
            game.hit()
        game.update(0.01)
    assert game.state == OVER and game.score == 99
    assert game.walls == 4 and seen


# ---- the new games ---------------------------------------------------------
@pytest.mark.parametrize("kind", KINDS)
@pytest.mark.parametrize("bricks", ["plain", "steel"])
def test_every_new_game_can_be_played(kind, bricks):
    best = 0
    for seed in range(3):
        game = Bounce(kind, seed, bricks=bricks, gifts=seed == 1)
        follow(game, 150)
        best = max(best, game.stage if kind != "endless" else game.score)
    assert best >= (2 if kind != "endless" else 60)


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("speed", SPEEDS)
def test_all_widths_and_speeds(width, speed):
    game = Bounce("stages", 2, speed, width)
    assert game.width == WIDTHS[width]
    follow(game, 40)
    assert game.score > 5


def test_three_balls_and_the_end():
    game = Bounce("stages", 4, "fast")
    for _ in range(2000):
        game.serve()
        game.update(0.1)
    assert game.state == OVER and game.balls == 0


def test_the_ends_of_the_paddle():
    game = Bounce("stages", 4)
    for off, slant in ((-1, -2), (0, 1), (1, 2)):
        ball = Ball(0, 0, 1, True)
        game.turn(ball, game.center + off)
        assert ball.slant == slant


def test_an_endless_game_ends_when_the_bricks_are_low():
    game = Bounce("endless", 4)
    game.serve()
    for _ in range(12):
        if game.state != OVER:
            game.press_down()
    assert game.state == OVER and ("too deep",) in game.events


def test_the_same_number_gives_the_same_walls():
    a, b = (Bounce("stages", seed, pattern=5) for seed in (1, 2))
    assert a.field.bricks == b.field.bricks
    a, b = (Bounce("stages", seed) for seed in (1, 2))
    assert a.field.bricks != b.field.bricks


def test_gifts():
    game = Bounce("stages", 4)
    game.give("wide")
    assert game.width == 5
    for _ in range(8):
        ball = Ball(game.center, ROWS - 2, 1, True)
        game.flying = [ball]
        game.at_paddle(ball, game.center)
    assert game.width == 3
    before = game.step_time
    game.give("slow")
    assert game.step_time > before
    game.give("ball")
    assert game.balls == 4


def test_practice():
    game = Bounce("catch", 3)
    follow(game, 60, wiggle=False)
    assert game.state == OVER and game.caught >= 9
    game = Guess(5, 2)
    game.paddle = (game.answer + 3) % COLUMNS
    game.serve()
    while game.state != OVER:
        game.paddle = game.answer
        game.serve()
    assert game.good == 4


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    for key in (pygame.K_LEFT, pygame.K_SPACE, pygame.K_RIGHT):
        app.key(key)
        run_for(app, 0.4, 0.02)
        app.key_up(key)
        app.draw()
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    run_for(app, 6, 0.02)
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


@pytest.mark.parametrize("line, wanted", [("The original game", 8),
                                          ("Stages", 8), ("Catch", 8)])
def test_a_blind_player_can_follow_by_ear(app, line, wanted):
    """This player only knows the sounds: the note of the place where the
    ball will land, the notes of the steps, and the bell."""
    if line != "The original game":
        app.set_option("Game type", "extended")
    app.start_play(line, 7)
    run_for(app, 1)
    goal, mine, there = None, 5, False
    heard = rackets = 0
    for i in range(6000):
        if app.game.state == SERVE:
            app.key(pygame.K_SPACE)
            goal = None
        run_for(app, 0.01, 0.01)
        for channel, name, *rest in app.played[heard:]:
            details = rest[0] if rest and isinstance(rest[0], tuple) \
                else rest
            if name == "lands":
                goal, there = details[0], False
            elif name == "step":
                mine, there = details[0], details[1]
            elif name == "racket":
                rackets, goal = rackets + 1, None
        heard = len(app.played)
        if goal is not None and not there and i % 10 == 0 and goal != mine:
            key = pygame.K_LEFT if goal < mine else pygame.K_RIGHT
            app.key(key)
            app.key_up(key)
        if rackets >= wanted:
            break
    assert rackets >= wanted


def test_one_button_with_keys(app):
    app.start_play("One button", 3)
    run_for(app, 1)
    app.key(pygame.K_SPACE)
    for _ in range(3):
        before = len(app.played)
        for _ in range(500):
            run_for(app, 0.01, 0.01)
            if any(sound[1] == "now" for sound in app.played[before:]):
                break
        run_for(app, 0.1, 0.01)                  # a quick player
        app.key(pygame.K_SPACE)
    assert app.game.score >= 3 and app.game.balls == 5


def test_a_slower_tempo_is_not_kept(app):
    for tempo, kept in (("half", False), ("as the handheld", True)):
        app.set_option("Tempo", tempo)
        app.start_play("The original game", 3)
        app.game.score, app.game.balls = 30, 1
        app.game.serve()
        app.game.ball = Ball(0, 5, 0, True)
        app.game.paddle = 5
        app.game.fly()
        run_for(app, 3)
        assert ("original" in app.records) == kept


def test_missing_tells_where_it_came_down(app):
    app.start_play("The original game", 3)
    run_for(app, 1)
    app.key(pygame.K_SPACE)
    app.game.ball = Ball(1, 5, 0, True)
    run_for(app, 0.3, 0.01)
    assert app.game.state != FLY
    run_for(app, 3, 0.05)
    assert "Missed by 2 columns. It came down left of you." in \
        " ".join(app.spoken)


def test_the_bricks_in_words(app):
    app.start_play("The original game", 3)
    del app.game.field.bricks[3, 1]
    app.key(pygame.K_b)
    assert app.spoken[-1].endswith(
        "20 bricks. Row 3: 1 to 7; row 2: 1 to 3, 5 to 7; row 1: 1 to 7.")
