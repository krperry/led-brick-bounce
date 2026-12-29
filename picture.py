"""Draws LED Brick Bounce: the cream case with three arrows, the brown case
with one button, and the new field."""
import pygame

from classic import FLY, LIGHTS
from device import AMBER, CYAN, Device
from field import STEEL
from panel import BLACK, RED, WHITE, YELLOW

CREAM, ORANGE = (226, 222, 200), (214, 62, 40)
BROWN = (84, 44, 54)


class Board(Device):
    CASE, TRIM = (32, 34, 62), (170, 180, 240)

    def bar(self, surface, rect, on, color=RED) -> None:
        """A light in the shape of a bar."""
        rect = pygame.Rect(rect)
        if on:
            pygame.draw.rect(surface, color, rect, border_radius=3)
        else:
            pygame.draw.rect(surface, (90, 90, 90) if self.contrast
                             else (44, 16, 20), rect, 1, border_radius=3)

    # ---- the paddle of 1980 ----------------------------------------------
    def handheld(self, surface, play) -> None:
        g = play.game
        plain = self.contrast
        self.body(surface, (420, 134, 360, 540), CREAM, radius=34)
        pygame.draw.rect(surface, BLACK, (470, 150, 260, 34),
                         border_radius=6)
        self.text(surface, "LED BRICK BOUNCE", (600, 168), 20)
        self.lens(surface, (464, 196, 272, 360), radius=20)
        self.text(surface, "SCORE", (528, 224), 18)
        pygame.draw.rect(surface, WHITE, (580, 206, 100, 42), 2)
        self.segments_at(surface, (630, 228), f"{g.score:3}", 14, RED)
        for r in range(7):
            for c in range(7):
                x, y = 484 + c * 34, 268 + r * 42
                here = bool(g.ball) and (g.ball.x, g.ball.y) == (c, r)
                if 3 <= r <= 5:          # small round lights
                    self.lamp(surface, (x + 14, y + 5), here, RED, 6)
                else:
                    on = here or (c, r) in g.field.bricks or \
                        r == 6 and c == g.paddle
                    self.bar(surface, (x, y, 28, 10), on)
        color = BLACK if plain else ORANGE
        for key, points in ((pygame.K_LEFT, ((470, 602), (496, 582),
                                             (540, 582), (540, 622),
                                             (496, 622))),
                            (pygame.K_SPACE, ((600, 566), (624, 588),
                                              (624, 632), (576, 632),
                                              (576, 588))),
                            (pygame.K_RIGHT, ((730, 602), (704, 582),
                                              (660, 582), (660, 622),
                                              (704, 622)))):
            pygame.draw.polygon(surface, color, points)
            pygame.draw.polygon(surface, WHITE if plain else (120, 30, 20),
                                points, 2)
            left = min(x for x, _ in points)
            top = min(y for _, y in points)
            self.hot.append((pygame.Rect(
                left, top, max(x for x, _ in points) - left,
                max(y for _, y in points) - top), key))
        self.text(surface, f"BALLS {g.balls}", (960, 380), 26)

    # ---- one button, of 1979 ---------------------------------------------
    def one_button(self, surface, play) -> None:
        g = play.game
        self.body(surface, (410, 134, 380, 540), BROWN, radius=18)
        self.lens(surface, (440, 146, 320, 416), radius=10)
        self.text(surface, "LED BRICK BOUNCE", (540, 176), 16, ORANGE)

        def spot(x, y):                  # from the measures of the window
            return 440 + (x - 6.5) * 10.46, 152 + (y - 35) * 8.6
        pygame.draw.rect(surface, WHITE, (664, 162, 84, 62), 2)
        self.segments_at(surface, (706, 194), f"{g.score:2}", 20, RED)
        a, b = spot(8, 47.5), spot(35.6, 55.5)
        pygame.draw.rect(surface, WHITE, (*a, b[0] - a[0], b[1] - a[1]), 2)
        a, b = spot(10.1, 55.5), spot(33.5, 77)
        pygame.draw.lines(surface, WHITE, False, (
            a, (a[0], b[1]), b, (b[0], a[1])), 2)
        for c in range(8):
            for r in range(3):
                x, y = spot(10 + 3 * c, 50 + 1.5 * r)
                self.bar(surface, (x, y, 26, 9), (c, r) in g.bricks)
        for name, (x, y) in LIGHTS.items():
            self.lamp(surface, spot(x + 0.5, y + 0.5),
                      g.state == FLY and g.light == name, RED, 7)
        x, y = spot(21.8, 77)
        pygame.draw.line(surface, ORANGE, (x - 18, y), (x + 18, y), 5)
        self.text(surface, "HIT", (x + 44, y + 9), 13)
        self.text(surface, "OUT", (x + 44, y + 28), 13)
        self.key(surface, (490, 590, 160, 50), "HIT", pygame.K_SPACE,
                 BLACK if self.contrast else ORANGE, WHITE, 22)
        self.key(surface, (680, 594, 60, 42), "BALL", pygame.K_SPACE,
                 (40, 40, 44), WHITE, 15)
        self.text(surface, f"BALLS {g.balls}", (960, 380), 26)

    # ---- the new field ---------------------------------------------------
    def modern(self, surface, play) -> None:
        g = play.game
        left, top, wide, high = 320, 150, 48, 39
        columns, rows = g.field.columns, g.field.rows
        self.lens(surface, (left - 10, top - 10, columns * wide + 20,
                            rows * high + 20))
        for (c, r), hits in g.field.bricks.items():
            rect = pygame.Rect(left + c * wide + 3, top + r * high + 8,
                               wide - 6, high - 16)
            if hits == STEEL:            # crossed out
                pygame.draw.rect(surface, WHITE, rect, 3)
                pygame.draw.line(surface, WHITE, rect.topleft,
                                 rect.bottomright, 3)
            else:
                self.bar(surface, rect, True, AMBER if hits > 1 else RED)
                if hits > 1:             # a hard one has a line in it
                    pygame.draw.line(surface, BLACK, rect.midleft,
                                     rect.midright, 4)
        for i, ball in enumerate(g.flying):
            place = (left + ball.x * wide + wide // 2,
                     top + ball.y * high + high // 2)
            pygame.draw.circle(surface, WHITE if i == 0 else CYAN, place, 11)
            pygame.draw.circle(surface, BLACK, place, 5)
        pygame.draw.rect(surface, YELLOW, (
            left + g.paddle * wide + 2, top + (rows - 1) * high + 10,
            g.width * wide - 4, 14), border_radius=6)
        if hasattr(g, "balls"):
            catch = g.kind == "catch"
            for y, name, value in (
                    (200, "CAUGHT" if catch else "SCORE",
                     g.caught if catch else g.score),
                    (350, "BALLS", g.balls),
                    (500, "" if catch else "STAGE",
                     "" if catch else g.stage)):
                self.text(surface, name, (1000, y), 22)
                self.segments_at(surface, (1000, y + 52), str(value), 28,
                                 RED)
        for i, (name, key) in enumerate((
                ("LEFT", pygame.K_LEFT), ("SPACE", pygame.K_SPACE),
                ("RIGHT", pygame.K_RIGHT))):
            self.key(surface, (100, 260 + i * 90, 150, 64), name, key,
                     size=20)


def draw_icon(big: pygame.Surface) -> None:
    big.fill((24, 26, 50))
    for r in range(3):
        for c in range(4):
            if (r, c) != (2, 1):
                pygame.draw.rect(big, (RED, AMBER, YELLOW)[r], (
                    50 + c * 236, 80 + r * 130, 216, 96), border_radius=20)
    pygame.draw.circle(big, WHITE, (420, 620), 70)
    pygame.draw.rect(big, CREAM, (250, 860, 480, 80), border_radius=36)
