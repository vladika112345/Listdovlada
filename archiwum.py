"""Autor: Bartosz -- zapis historii listow do pliku .txt (dodatek z punktu 4)."""


class Archiwum:
    def __init__(self, nazwa_pliku="historia.txt"):
        self._nazwa_pliku = nazwa_pliku

    @property
    def nazwa_pliku(self):
        return self._nazwa_pliku

    def zapisz(self, historia):
        with open(self._nazwa_pliku, "w", encoding="utf-8") as plik:
            for numer, (list_, odpowiedz) in enumerate(historia, start=1):
                plik.write(f"--- List nr {numer} ---\n{list_}\n{odpowiedz}\n\n")
        return self._nazwa_pliku
