"""Autor: Vlad -- klasa ListDoMikolaja (autor, wiek, tresc)."""


class ListDoMikolaja:
    def __init__(self, autor, wiek, tresc):
        self._autor = autor
        self._wiek = wiek
        self._tresc = tresc

    @property
    def autor(self):
        return self._autor

    @property
    def wiek(self):
        return self._wiek

    @property
    def tresc(self):
        return self._tresc

    def __str__(self):
        return f"List od: {self._autor} ({self._wiek} lat)\n{self._tresc}"
