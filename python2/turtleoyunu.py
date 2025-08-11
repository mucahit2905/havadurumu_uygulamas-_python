import turtle
import random

# Ekran
ekran = turtle.Screen()
ekran.setup(width=600, height=600)
ekran.bgcolor("lightblue")
# Karakter
karakter = turtle.Turtle()
karakter.shape("turtle")
karakter.color("green")

karakter.penup()
karakter.goto(0, 0)

# Skor
puan = 0
skor = turtle.Turtle()
skor.hideturtle()
skor.penup()
skor.goto(0, 250)
skor.write(f"Skor: {puan}", align="center", font=("Arial", 20, "bold"))

# Timer
sure = 30
zaman = turtle.Turtle()
zaman.hideturtle()
zaman.penup()
zaman.goto(0, 200)



def geri_say():
    global sure
    x=random.randint(-200,200)
    y=random.randint(-200,200)
    zaman.clear()
    zaman.write(f"Time: {sure}", align="center", font=("Arial", 20, "bold"))
    sure -= 1
    if sure >= 0:
        ekran.ontimer(geri_say, 1000)  # 1000 ms = 1 saniye
        karakter.goto(x,y)

    else:
        zaman.clear()
        zaman.write("Süre doldu!", align="center", font=("Arial", 20, "bold"))


# Tıklama fonksiyonu
def tiklandi(x, y):
    global puan
    puan += 1
    skor.clear()
    skor.write(f"Skor: {puan}", align="center", font=("Arial", 20, "bold"))


karakter.onclick(tiklandi)

# Timer başlat
geri_say()

turtle.done()
