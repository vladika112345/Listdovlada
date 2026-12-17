from mikolaj_bartek import Mikolaj


class Archiwum:
    def __init__(self, nazwa_pliku="historia.txt"):
        self._nazwa_pliku = nazwa_pliku

    def zapisz(self, historia):
        with open(self._nazwa_pliku, "w", encoding="utf-8") as plik:
            for numer, (list_, odpowiedz) in enumerate(historia, start=1):
                plik.write(f"--- List nr {numer} ---\n{list_}\n{odpowiedz}\n\n")
        return self._nazwa_pliku


class Poczta:
    def __init__(self):
        self._mikolaj = Mikolaj()
        self._archiwum = Archiwum()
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
        print(f"\nMikołaj przeczytał już {self._mikolaj.przeczytane} list(ów).")

    def zapisz_historie(self):
        if not self._historia:
            print("Nie ma czego zapisać.")
            return
        nazwa = self._archiwum.zapisz(self._historia)
        print(f"Zapisano do {nazwa}")
