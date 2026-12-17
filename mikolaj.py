"""Autor: Bartosz -- Mikolaj ma 10 odpowiedzi i losuje jedna."""

import random

from odpowiedzi import Odpowiedz, OdpowiedzDlaGrzecznych, OdpowiedzDlaMaluchow


class Mikolaj:
    def __init__(self):
        self._odpowiedzi = [
            Odpowiedz("Ho ho ho, {imie}! Twój list dotarł, elfy już pakują prezent!"),
            Odpowiedz("{imie}, renifery mówią, że byłeś/aś w tym roku bardzo grzeczny/a!"),
            Odpowiedz("Kochany/a {imie}, postaram się spełnić Twoje życzenie."),
            Odpowiedz("{imie}, Rudolf przeczytał Twój list i aż zaświecił mu się nos!"),
            Odpowiedz("Dziękuję za list, {imie}! Zostaw mi w Wigilię pierniczka."),
            Odpowiedz("{imie}, mam dużo listów, ale Twój bardzo mnie rozbawił!"),
            Odpowiedz("Elfy muszą jeszcze sprawdzić, czy {imie} sprzątał/a pokój..."),
            Odpowiedz("{imie}, najważniejszy prezent to czas z rodziną!"),
            Odpowiedz("Ho ho! {imie}, Twój prezent będzie wyjątkowo duży... albo mały :)"),
            Odpowiedz("{imie}, do zobaczenia w Wigilię! Idź wcześnie spać."),
        ]
        self._odpowiedzi_grzeczni = [
            OdpowiedzDlaGrzecznych("{imie}, dostaniesz coś ekstra!"),
            OdpowiedzDlaGrzecznych("{imie}, elfy dopisały Cię na złotą listę!"),
            OdpowiedzDlaGrzecznych("{imie}, Twój prezent poleci pierwszymi saniami!"),
        ]
        self._odpowiedzi_maluchy = [
            OdpowiedzDlaMaluchow("Cześć, {imie}!"),
            OdpowiedzDlaMaluchow("{imie}, dostałem Twój list!"),
            OdpowiedzDlaMaluchow("Ho ho, {imie}!"),
        ]
        self._przeczytane = 0

    def odpowiedz(self, list_):
        self._przeczytane += 1
        if list_.wiek < 5:
            wybrana = random.choice(self._odpowiedzi_maluchy)
        elif "grzeczn" in list_.tresc.lower():
            wybrana = random.choice(self._odpowiedzi_grzeczni)
        else:
            wybrana = random.choice(self._odpowiedzi)
        return f"Odpowiedź od Mikołaja:\n{wybrana.dla(list_)}\nŚw. Mikołaj"

    @property
    def przeczytane(self):
        return self._przeczytane
