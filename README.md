# List do Mikołaja 🎅

Świąteczny projekt z programowania obiektowego w Pythonie — Vlad i Bartosz.
Opis zadania: [docs/List_do_Mikolaja.pdf](docs/List_do_Mikolaja.pdf).

Użytkownik pisze list (imię, wiek, treść), Poczta wysyła go do Mikołaja,
a Mikołaj losuje jedną z 10 odpowiedzi i zwraca się do autora po imieniu.
Program pamięta historię i umie zapisać ją do `historia.txt`.

## Uruchomienie

Wystarczy Python 3 (bez dodatkowych bibliotek):

```
python main.py
```

Testy:

```
python -m unittest
```

## Podział pracy (po 3 pliki na osobę)

| Vlad | Bartosz |
|------|---------|
| `list_do_mikolaja.py` — klasa `ListDoMikolaja` | `odpowiedzi.py` — `Odpowiedz`, `OdpowiedzDlaGrzecznych`, `OdpowiedzDlaMaluchow` |
| `poczta.py` — klasa `Poczta` (wysyłanie, historia) | `mikolaj.py` — klasa `Mikolaj` (10 odpowiedzi, losowanie) |
| `main.py` — menu programu | `archiwum.py` — klasa `Archiwum` (zapis do pliku) |

`test_projekt.py` — test całości, wspólny.

## Programowanie obiektowe w projekcie

- **Hermetyzacja** — pola są prywatne (`_autor`, `_historia`…), dostęp przez `@property` i metody.
- **Kompozycja** — `Poczta` ma `Mikolaj` i `Archiwum`, `Mikolaj` ma listy obiektów `Odpowiedz`.
- **Dziedziczenie** — `OdpowiedzDlaGrzecznych` i `OdpowiedzDlaMaluchow` dziedziczą po `Odpowiedz`.
