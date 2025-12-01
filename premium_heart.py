#!/usr/bin/env python3
"""Premium heart (turtle) — corrected, runnable script.

Fixes applied:
- Removed invalid 8-digit hex color (alpha) and used a 6-digit hex.
- Used `tracer(0, 0)` + `update()` for faster drawing.
- Wrapped runner in `if __name__ == "__main__"` guard.
- Improved sampling of parametric curve to use `POINTS` value.
"""
import turtle
import math

# --- Settings ---
WIDTH, HEIGHT = 800, 800
BG_COLOR = "#222222"
GOLD = "#b545a2"       # adapted from README (removed alpha byte)
RED = "#C21A1A"
HIGHLIGHT = "#FFFFFF"
OUTLINE_SCALE = 1.08
POINTS = 360


def heart_point(t, scale=1.0):
    """Return (x, y) for parameter t (radians)."""
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t)
         - 5 * math.cos(2 * t)
         - 2 * math.cos(3 * t)
         - math.cos(4 * t))
    return scale * x, scale * y


def draw_heart(turtle_obj, scale=10, color_fill=None, color_pen=None, pen_size=1):
    pts = []
    for i in range(POINTS + 1):
        t = (i / POINTS) * (2 * math.pi)
        x, y = heart_point(t, scale=scale)
        pts.append((x, y))

    if color_fill:
        turtle_obj.color(color_pen or color_fill, color_fill)
    else:
        turtle_obj.color(color_pen or "black")

    turtle_obj.pensize(pen_size)

    turtle_obj.penup()
    startx, starty = pts[0]
    turtle_obj.goto(startx, starty)
    turtle_obj.pendown()

    if color_fill:
        turtle_obj.begin_fill()

    for (x, y) in pts:
        turtle_obj.goto(x, y)

    if color_fill:
        turtle_obj.end_fill()


def main():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Premium Heart (turtle)")
    screen.bgcolor(BG_COLOR)

    # Speed up drawing; we call update() once at the end
    screen.tracer(0, 0)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()

    SCALE = 16

    # 1) Draw gold border
    t.goto(0, -40)
    t.pendown()
    draw_heart(t, scale=SCALE * OUTLINE_SCALE, color_fill=GOLD, color_pen=GOLD, pen_size=2)

    # 2) Draw inner red heart
    t.penup()
    t.goto(0, -40)
    t.pendown()
    draw_heart(t, scale=SCALE, color_fill=RED, color_pen=RED, pen_size=1)

    # 3) Add glossy highlight
    hl = turtle.Turtle()
    hl.hideturtle()
    hl.speed(0)
    hl.penup()
    hl.goto(-25, 85)
    hl.setheading(30)
    hl.color(HIGHLIGHT)
    hl.pensize(1)
    hl.pendown()
    hl.begin_fill()
    steps = 80
    rx, ry = 70, 30
    for i in range(steps + 1):
        ang = (i / steps) * (2 * math.pi)
        x = rx * math.cos(ang)
        y = ry * math.sin(ang)
        hl.goto(-25 + x * 0.7, 85 + y * 0.7 - (0.15 * x))
    hl.end_fill()

    # 4) Inner shadow
    sh = turtle.Turtle()
    sh.hideturtle()
    sh.speed(0)
    sh.penup()
    sh.goto(10, -30)
    sh.color("#7a0000")
    sh.pensize(1)
    sh.pendown()
    sh.begin_fill()
    steps = 60
    rx, ry = 60, 22
    for i in range(steps + 1):
        ang = (i / steps) * (2 * math.pi)
        x = rx * math.cos(ang)
        y = ry * math.sin(ang)
        sh.goto(10 + x * 0.5, -30 + y * 0.5 - (0.15 * x))
    sh.end_fill()

    # Final update and wait
    screen.update()
    screen.exitonclick()


if __name__ == "__main__":
    main()
