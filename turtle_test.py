from turtle import *
bgpic("plattegrond-groningen.png")
speed(10000)
def spot(color, title):
    fillcolor(color)
    begin_fill()
    for steps in range(360):
        forward(0.2)
        right(1)
    write(title)
    end_fill()

penup()
goto(320, 265)
pendown()
#maak hier een cirkeltje dat startpunt A markeert
spot("red", "A")

penup()
goto(-255, -285)
pendown()
#maak hier een cirkeltje dat startpunt B markeert
spot("blue", "B")

input("")
