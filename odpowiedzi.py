"""Autor: Bartosz -- szablony odpowiedzi Mikolaja (dziedziczenie po Odpowiedz)."""


class Odpowiedz:
    def __init__(self, tekst):
        self._tekst = tekst

    def dla(self, list_):
        return self._tekst.format(imie=list_.autor)


class OdpowiedzDlaGrzecznych(Odpowiedz):
    def dla(self, list_):
        return "Wiem, że byłeś/aś grzeczny/a! " + super().dla(list_)


class OdpowiedzDlaMaluchow(Odpowiedz):
    def dla(self, list_):
        return super().dla(list_) + " Buziaki od Mikołaja!"
