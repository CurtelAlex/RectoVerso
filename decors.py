import turtle as t
t.speed(0)
ecran=t.Screen()
ecran.setup(width=1., height=1.)
t.bgcolor("#6B4F33")
LARGEUR, HAUTEUR = t.window_width(), t.window_height()

def rectangle(coord, longueurs):
    t.penup()
    t.goto(coord)
    t.pendown()
    for i in range(4):
        t.fd(longueurs[i%2])
        t.lt(90)
    

def barnum():
    
    t.fillcolor("#474645")
    t.begin_fill()
    rectangle(((-1/2)*LARGEUR, -HAUTEUR/2), (LARGEUR, 2*HAUTEUR/7), )
    t.end_fill()

    t.fillcolor("#3A1F04")
    t.begin_fill()
    rectangle(((-1/2)*LARGEUR, -3*HAUTEUR/14), (LARGEUR, HAUTEUR/12))
    t.end_fill()

    t.fillcolor("#6B3805")
    t.begin_fill()
    rectangle(((-1/2)*LARGEUR, -11*HAUTEUR/84), (LARGEUR, 11*HAUTEUR/84))
    t.end_fill()

def mur():
    for i in range(25):
        for k in range(5):
            t.pendown()
            rectangle((-LARGEUR/2+i*LARGEUR/25, 0-(i%2)*HAUTEUR/16+HAUTEUR*k/8), (LARGEUR/25, HAUTEUR/8))

def robot():
#bras
    for i in range(-1, 3, 2):
        t.fillcolor("#474645")
        t.pu()
        t.goto(i*LARGEUR/6, HAUTEUR/6)
        t.pd()
        t.begin_fill()
        t.circle(i*HAUTEUR/6, extent=-90)
        t.lt(-90)
        t.fd(-i*HAUTEUR/12)
        t.lt(-90)
        t.circle(-i*HAUTEUR/12, extent=-90)
        t.pu()
        t.end_fill()
#corps
    t.fillcolor("grey")
    t.begin_fill()
    rectangle((-LARGEUR/6, 0), (LARGEUR/3, HAUTEUR/6))
    t.end_fill()
#cou
    t.fillcolor("#474645")
    t.begin_fill()
    rectangle((-LARGEUR/24, HAUTEUR/6), (LARGEUR/12, HAUTEUR/18))
    t.end_fill()
#tête
    t.fillcolor("grey")
    t.begin_fill()
    rectangle((-LARGEUR/8,4*HAUTEUR/18), (LARGEUR/4, HAUTEUR/4))
    t.end_fill()
    t.penup()

def zone_texte():
    t.fillcolor("white")
    t.begin_fill()
    rectangle((3*LARGEUR/11, HAUTEUR/15), (250, 100))
    t.end_fill()

def etageres():
    for i in range(-1, 3, 2):
        t.fillcolor("#3A1F04")
        t.begin_fill()
        rectangle((i*7*LARGEUR/16, HAUTEUR/4), (-i*LARGEUR/4, HAUTEUR/25))
        t.end_fill()
        t.fillcolor("gold")
        t.begin_fill()
        rectangle((LARGEUR*((i/2)-(i*5/32)), HAUTEUR/4), (-i*LARGEUR/16, -HAUTEUR/50))
        t.end_fill()



mur()
barnum()
robot()
zone_texte()
etageres()

t.exitonclick()