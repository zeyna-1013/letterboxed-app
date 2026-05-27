# -*- coding: utf-8 -*-
"""
Created on Tue Apr 28 14:54:21 2026

@author: Zeynanur Bolat
"""
import sqlite3
veritabani=sqlite3.connect("film.db")
imlec=veritabani.cursor()
sorgu="create table if not exists film (film_adı,tür,yıl)"
imlec.execute(sorgu)
veritabani.commit()





filmler = {}

kullanicilar = {
    "admin": {"sifre": "admin123", "rol": "admin"},
    "zeynanur": {"sifre": "1234", "rol": "kullanici"}
}

# YARDIMCI FONKSİYON
def ortalama(film_adi):
    puanlar = filmler[film_adi]["puanlar"]
    if not puanlar:
        return "Puan yok"
    return round(sum(puanlar) / len(puanlar), 1)

# ORTAK FONKSİYONLAR (admin ve kullanıcı ikisi de kullanır)
def film_ekle():
    ad = input("Film adı: ")
    if ad in filmler:
        print(" Bu film zaten var!")
        return
    tur = input("Tür: ")
    yil = input("Yıl: ")
    filmler[ad] = {"tur": tur, "yil": yil, "puanlar": []}
    print(f"'{ad}' eklendi!")



def filmleri_listele():
    if not filmler:
        print(" Henüz film eklenmedi.")
        return
    print("film listesi")
   
    for ad, bilgi in filmler.items():
        print(f" {ad} | {bilgi['tur']} | {bilgi['yil']} |  {ortalama(ad)}")

def puan_ver():
    ad = input("Film adı: ")
    if ad not in filmler:
        print(" Film bulunamadı!")
        return
    try:
        puan = int(input("Puanınız (1-10): "))
        if 1 <= puan <= 10:
            filmler[ad]["puanlar"].append(puan)
            print(f" Puan eklendi! Yeni ortalama: {ortalama(ad)}")
        else:
            print(" 1-10 arası girin!")
    except ValueError:
        print(" Geçersiz giriş!")

# SADECE ADMİN
def film_sil():
    ad = input("Silinecek film: ")
    if ad in filmler:
        del filmler[ad]
        print(f" '{ad}' silindi.")
    else:
        print("Film bulunamadı!")

# GİRİŞ
def giris_yap():
    ad = input("Kullanıcı adı: ")
    sifre = input("Şifre: ")
    if ad in kullanicilar and kullanicilar[ad]["sifre"] == sifre:
        print(f" Hoş geldin {ad}!")
        return ad, kullanicilar[ad]["rol"]
    print(" Hatalı giriş!")
    return None, None

# MENÜ
def menu(kullanici_adi, rol):
    while True:
        print("\n MENÜ")
        print("1. Film Ekle")
        print("2. Filmleri Listele")
        print("3. Puan Ver")
        if rol == "admin":
            print("4. Film Sil")
            print("5. Çıkış")
        else:
            print("4. Çıkış")

        secim = input("Seçim: ")

        if secim == "1":
            film_ekle()
        elif secim == "2":
            filmleri_listele()
        elif secim == "3":
            puan_ver()
        elif secim == "4" and rol == "admin":
            film_sil()
        elif (secim == "4" and rol == "kullanici") or (secim == "5" and rol == "admin"):
            print(" Çıkış yapıldı.")
            break
        else:
            print(" Geçersiz seçim!")

# ANA SONSUZ DÖNGÜ
print(" FİLM YÖNETİM SİSTEMİ")


while True:
    kullanici_adi, rol = giris_yap()
    if kullanici_adi:
        menu(kullanici_adi, rol)
    
    print("\n1. Tekrar giriş yap")
    print("2. Programdan çık")
    secim = input("Seçim: ")
    if secim == "2":
        print(" Görüşürüz!")
        break
    
    