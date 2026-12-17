import os
import sys

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bartosz"))

from list_do_mikolaja_vladek import ListDoMikolaja
from poczta_vladek import Poczta


def wczytaj_wiek():
    while True:
        tekst = input("Ile masz lat? ")
        if tekst.isdigit():
            return int(tekst)
        print("Podaj liczbę.")


def napisz_list(poczta):
    autor = input("Jak masz na imię? ").strip() or "Anonim"
    wiek = wczytaj_wiek()
    tresc = input("Treść listu: ")
    list_ = ListDoMikolaja(autor, wiek, tresc)
    print("\n" + poczta.wyslij(list_))


def main():
    poczta = Poczta()
    while True:
        print("\n=== List do Mikołaja ===")
        print("1. Napisz list")
        print("2. Historia listów")
        print("3. Zapisz historię do pliku")
        print("4. Wyjście")
        wybor = input("Wybierz: ").strip()
        if wybor == "1":
            napisz_list(poczta)
        elif wybor == "2":
            poczta.pokaz_historie()
        elif wybor == "3":
            poczta.zapisz_do_pliku()
            print("Zapisano do historia.txt")
        elif wybor == "4":
            print("Wesołych Świąt!")
            break
        else:
            print("Nie ma takiej opcji.")


if __name__ == "__main__":
    main()
