from mikolaj_bartek import Mikolaj


class Poczta:
    def __init__(self):
        self._mikolaj = Mikolaj()
        self._historia = []

    def wyslij(self, list_):
        odpowiedz = self._mikolaj.odpowiedz(list_)
        self._historia.append((list_, odpowiedz))
        return odpowiedz

    def pokaz_historie(self):
        if not self._historia:
            print("Brak wysłanych listów.")
            return
        for numer, (list_, odpowiedz) in enumerate(self._historia, start=1):
            print(f"\n--- List nr {numer} ---")
            print(list_)
            print(odpowiedz)

    def zapisz_do_pliku(self, nazwa="historia.txt"):
        with open(nazwa, "w", encoding="utf-8") as plik:
            for numer, (list_, odpowiedz) in enumerate(self._historia, start=1):
                plik.write(f"--- List nr {numer} ---\n{list_}\n{odpowiedz}\n\n")
