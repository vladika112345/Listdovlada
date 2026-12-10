
import random

class Odpowiedz:
    def __init__(self, tekst):
        self.tekst = tekst

    def dla(self, list_):
        return self.tekst.format(imie=list_.autor)


class Mikolaj:
    def __init__(self):
        self.odpowiedzi = [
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

    def odpowiedz(self, list_):
        wybrana = random.choice(self.odpowiedzi)
        return f"Odpowiedź od Mikołaja:{wybrana.dla(list_)}Św. Mikołaj"
,