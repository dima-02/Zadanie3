from turtle import *
from random import randint,choice
from duze_cyfry import daj_cyfre



def czy_pusta(x,y,a,Mozaika):
    for i in range(5):
        for j in range(5):
            if Mozaika[y+i][x+j] != " " and a[i][j] == "#":
                return False
    return True


colors = ["yellow", "green", "blue"]
color(choice(colors))
tracer(0,0)
wymiary = 50
rozmiar = 10
Mozaika = [[" " for j in range(wymiary)] for i in range(wymiary)]
for i in range(100000):
    color(choice(colors))
    pusta = True
    x = randint(1,wymiary-6)
    y = randint(1,wymiary-6)
    a = daj_cyfre(randint(0,9))
    """
    for n in range(5):
        for m in range(5):
            if Mozaika[y+n][x+m] != " ":
                pusta = False"""

    if czy_pusta(x,y,a,Mozaika):
        kolory = set()
        for n in range(-1,6):
            for m in range(-1,6):
                if n == -1 or n == 5 or m == -1 or m == 5:
                    pole = Mozaika[y + n][x + m]
                    if pole != " ":
                        kolory.add(pole)
        dos_kolory = [c for c in colors if c not in kolory]
        if dos_kolory:
            cur_color = choice(dos_kolory)
            color("black",cur_color)

            for n in range(5):
                for m in range(5):
                    if a[n][m] == "#":
                        Mozaika[y + n][x + m] = cur_color
                        penup()
                        pos_x = -wymiary * (rozmiar // 2) + (x + m) * rozmiar
                        pos_y = wymiary * (rozmiar // 2) - (y + n) * rozmiar
                        goto(pos_x, pos_y)
                        pendown()
                        begin_fill()
                        for k in range(4):
                            left(90)
                            forward(rozmiar)
                        end_fill()
                    penup()
                    forward(rozmiar)

penup()
hideturtle()
update()
done()
