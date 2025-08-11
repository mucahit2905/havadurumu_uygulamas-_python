import requests
from tkinter import *

def havadurumu_getir():
    sehir = sehir_giris.get()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={sehir}&appid=0510d252d9b2a3c9d7a69effdf8c66aa&lang=tr&units=metric"

    yanit = requests.get(url)
    if yanit.status_code == 200:
        veri = yanit.json()
        havadurumu = veri["weather"][0]["description"]
        derece = veri["main"]["temp"]
        sonuc = f"{sehir.capitalize()} için hava: {havadurumu}, {derece}°C"
    else:
        sonuc = "Şehir bulunamadı veya hata oluştu."

    sonuc_etiketi.config(text=sonuc)



pencere = Tk()
pencere.title("Hava Durumu Uygulaması")
pencere.geometry("400x300")
pencere.configure(bg="#77BEF0")

etiket = Label(pencere, text="Şehir Giriniz:",width=20,bg="#FFCB61")
etiket.pack(pady=10)

sehir_giris = Entry(pencere,width=24)
sehir_giris.pack(pady=10)

buton = Button(pencere, text="Hava Durumunu Getir", command=havadurumu_getir,width=20,bg="#FFCB61")
buton.pack(pady=10)

sonuc_etiketi = Label(pencere, text="", bg="#77BEF0")
sonuc_etiketi.pack()

pencere.mainloop()
