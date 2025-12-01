# premium turtle heart.py 
python premium heart turtle.py
import turtle
import math

# --- Settings ---
WIDTH, HEIGHT = 800, 800
BG_COLOR = "#222222"        # dark background
GOLD = "#b545a2ff"            # gold-ish
RED = "#C21A1A"             # rich red
HIGHLIGHT = "#FFFFFF"       # white highlight
OUTLINE_SCALE = 1.08        # scale for gold border relative to red heart
POINTS = 360                # number of points to draw the param curve

# --- Helper: parametric heart curve (classic heart formula) ---
def heart_point(t, scale=1.0):
    # t in radians
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t) -
         5 * math.cos(2 * t) -
         2 * math.cos(3 * t) -
         math.cos(4 * t))
    return scale * x, scale * y

def draw_heart(turtle_obj, scale=10, color_fill=None, color_pen=None, pen_size=1):
    pts = []
    for deg in range(0, POINTS + 1):
        t = math.radians(deg)
        x, y = heart_point(t, scale=scale)
        pts.append((x, y))

    if color_fill:
        turtle_obj.color(color_pen or color_fill, color_fill)
    else:
        turtle_obj.color(color_pen or "black")

    turtle_obj.pensize(pen_size)

    # move to start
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

# --- Setup screen and main turtle ---
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.title("Premium Heart (turtle)")
screen.bgcolor(BG_COLOR)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)         # fastest
t.up()

# center transform: turtle coords already centered, but scale and offset for nice size
SCALE = 16         # base scale multiplier (adjust to resize)

# 1) Draw gold border (slightly larger heart)
t.goto(0, -40)     # small translate so heart appears centered visually
t.down()
draw_heart(t, scale=SCALE * OUTLINE_SCALE, color_fill=GOLD, color_pen=GOLD, pen_size=2)

# 2) Draw inner red heart
t.up()
t.goto(0, -40)
t.down()
draw_heart(t, scale=SCALE, color_fill=RED, color_pen=RED, pen_size=1)

# 3) Add glossy highlight: a white-ish filled ellipse built from circles/arc
hl = turtle.Turtle()
hl.hideturtle()
hl.speed(0)
hl.up()
# Position highlight near top-left of heart
hl.goto(-25, 85)
hl.setheading(30)
hl.color(HIGHLIGHT)
hl.pensize(1)
hl.down()
hl.begin_fill()
# draw a stretched ellipse by drawing many short segments of a scaled circle
steps = 80
rx, ry = 70, 30   # radii for ellipse (adjust for highlight shape)
for i in range(steps + 1):
    ang = math.radians(i * (360 / steps))
    x = rx * math.cos(ang)
    y = ry * math.sin(ang)
    # small rotation/skew to match heart top curvature
    hl.goto(-25 + x * 0.7, 85 + y * 0.7 - (0.15 * x))
hl.end_fill()

# 4) Add a soft inner shadow near bottom to simulate depth (dark red shape)
sh = turtle.Turtle()
sh.hideturtle()
sh.speed(0)
sh.up()
sh.goto(10, -30)
sh.color("#7a0000")
sh.pensize(1)
sh.down()
sh.begin_fill()
steps = 60
rx, ry = 60, 22
for i in range(steps + 1):
    ang = math.radians(i * (360 / steps))
    x = rx * math.cos(ang)
    y = ry * math.sin(ang)
    sh.goto(10 + x * 0.5, -30 + y * 0.5 - (0.15 * x))
sh.end_fill()

# Final touches
turtle.update()
# keep window open until clicked
screen.exitonclick()