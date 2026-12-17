import random


class Odpowiedz:
    def __init__(self, tekst):
        self._tekst = tekst

    def dla(self, list_):
        return self._tekst.format(imie=list_.autor)


class OdpowiedzDlaGrzecznych(Odpowiedz):
    def dla(self, list_):
        return "Wiem, że byłeś/aś grzeczny/a! " + super().dla(list_)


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

    def odpowiedz(self, list_):
        if "grzeczn" in list_.tresc.lower():
            wybrana = random.choice(self._odpowiedzi_grzeczni)
        else:
            wybrana = random.choice(self._odpowiedzi)
        return f"Odpowiedź od Mikołaja:\n{wybrana.dla(list_)}\nŚw. Mikołaj"
