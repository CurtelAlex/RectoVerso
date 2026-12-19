import turtle as t

tdec=t.Turtle()

toeil=t.Turtle()
tbouche=t.Turtle()

tpions=t.Turtle()
tlettres=t.Turtle()
tbouteille=t.Turtle()

tdec.hideturtle()
tbouche.hideturtle()
tbouteille.hideturtle()
tlettres.hideturtle()
toeil.hideturtle()
tpions.hideturtle()

tdec.speed(0)
ecran=t.Screen()
ecran.setup(width=1., height=1.)
t.bgcolor("#6B4F33")
LARGEUR, HAUTEUR = t.window_width(), t.window_height()

def rectangle(coord, longueurs):
    tdec.penup()
    tdec.goto(coord)
    tdec.pendown()
    for i in range(4):
        tdec.fd(longueurs[i%2])
        tdec.lt(90)

def rond(coord, rayon, t, arc=360):
    t.penup()
    t.goto(coord)
    t.pendown()
    t.circle(rayon, arc)
    t.penup()

def barnum():
    
    tdec.fillcolor("#474645")
    tdec.begin_fill()
    rectangle(((-1/2)*LARGEUR, -HAUTEUR/2), (LARGEUR, 2*HAUTEUR/7), )
    tdec.end_fill()

    tdec.fillcolor("#3A1F04")
    tdec.begin_fill()
    rectangle(((-1/2)*LARGEUR, -3*HAUTEUR/14), (LARGEUR, HAUTEUR/12))
    tdec.end_fill()

    tdec.fillcolor("#6B3805")
    tdec.begin_fill()
    rectangle(((-1/2)*LARGEUR, -11*HAUTEUR/84), (LARGEUR, 11*HAUTEUR/84))
    tdec.end_fill()

def mur():
    for i in range(25):
        for k in range(5):
            tdec.pendown()
            rectangle((-LARGEUR/2+i*LARGEUR/25, 0-(i%2)*HAUTEUR/16+HAUTEUR*k/8), (LARGEUR/25, HAUTEUR/8))

def robot():
#bras
    for i in range(-1, 3, 2):
        tdec.fillcolor("#474645")
        tdec.pu()
        tdec.goto(i*LARGEUR/6, HAUTEUR/6)
        tdec.pd()
        tdec.begin_fill()
        tdec.circle(i*HAUTEUR/6, extent=-90)
        tdec.lt(-90)
        tdec.fd(-i*HAUTEUR/12)
        tdec.lt(-90)
        tdec.circle(-i*HAUTEUR/12, extent=-90)
        tdec.pu()
        tdec.end_fill()
#corps
    tdec.fillcolor("grey")
    tdec.begin_fill()
    rectangle((-LARGEUR/6, 0), (LARGEUR/3, HAUTEUR/6))
    tdec.end_fill()
#cou
    tdec.fillcolor("#474645")
    tdec.begin_fill()
    rectangle((-LARGEUR/24, HAUTEUR/6), (LARGEUR/12, HAUTEUR/18))
    tdec.end_fill()
#tête
    tdec.fillcolor("grey")
    tdec.begin_fill()
    rectangle((-LARGEUR/8,4*HAUTEUR/18), (LARGEUR/4, HAUTEUR/4))
    tdec.end_fill()
    tdec.penup()

def zone_texte():
    tdec.fillcolor("white")
    tdec.begin_fill()
    rectangle((3*LARGEUR/11, HAUTEUR/15), (250, 100))
    tdec.end_fill()

def etageres():
    for i in range(-1, 3, 2):
        tdec.fillcolor("#3A1F04")
        tdec.begin_fill()
        rectangle((i*7*LARGEUR/16, HAUTEUR/4), (-i*LARGEUR/4, HAUTEUR/25))
        tdec.end_fill()
        tdec.fillcolor("gold")
        tdec.begin_fill()
        rectangle((LARGEUR*((i/2)-(i*5/32)), HAUTEUR/4), (-i*LARGEUR/16, -HAUTEUR/50))
        tdec.end_fill()

def oeil(oeils):#oeils est une listes contenant en booléan la valleur des 3 yeux
    for i in range(-1, 2):
        coord=()
        rond(coord, 10, toeil)



#mur()
barnum()
robot()
zone_texte()
etageres()

t.exitonclick()