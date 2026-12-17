"""Test calosci (Vlad + Bartosz). Uruchom: python -m unittest"""

import os
import tempfile
import unittest

from archiwum import Archiwum
from list_do_mikolaja import ListDoMikolaja
from mikolaj import Mikolaj
from poczta import Poczta


class TestListDoMikolaja(unittest.TestCase):
    def test_pola_i_str(self):
        l = ListDoMikolaja("Ola", 8, "Chcę rower")
        self.assertEqual((l.autor, l.wiek, l.tresc), ("Ola", 8, "Chcę rower"))
        self.assertIn("Ola (8 lat)", str(l))


class TestMikolaj(unittest.TestCase):
    def test_ma_10_odpowiedzi_i_imie(self):
        m = Mikolaj()
        self.assertEqual(len(m._odpowiedzi), 10)
        self.assertIn("Ola", m.odpowiedz(ListDoMikolaja("Ola", 8, "rower")))
        self.assertEqual(m.przeczytane, 1)

    def test_grzeczni_i_maluchy(self):
        m = Mikolaj()
        self.assertIn("grzeczny/a!", m.odpowiedz(ListDoMikolaja("Ola", 8, "Byłam grzeczna")))
        self.assertIn("Buziaki", m.odpowiedz(ListDoMikolaja("Kuba", 3, "miś")))


class TestPocztaIArchiwum(unittest.TestCase):
    def test_wyslij_i_zapisz(self):
        p = Poczta()
        p.wyslij(ListDoMikolaja("Ola", 8, "rower"))
        with tempfile.TemporaryDirectory() as d:
            sciezka = os.path.join(d, "h.txt")
            Archiwum(sciezka).zapisz(p._historia)
            with open(sciezka, encoding="utf-8") as f:
                self.assertIn("List nr 1", f.read())


if __name__ == "__main__":
    unittest.main()
