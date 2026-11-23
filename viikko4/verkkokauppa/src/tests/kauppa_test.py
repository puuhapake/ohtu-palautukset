import unittest
from unittest.mock import ANY, Mock, call

from kauppa import Kauppa
from tuote import Tuote


class TestKauppa(unittest.TestCase):
    def setUp(self):
        self.pankki_mock = Mock()
        self.viitegeneraattori_mock = Mock()
        self.viitegeneraattori_mock.uusi.return_value = 42

        self.tuotteet = {
            1: Tuote(1, "maito", 5),
            2: Tuote(2, "margariini", 7),
            3: Tuote(3, "kahvi", 14),
        }

        self.saldot = {
            1: 10,
            2: 10,
            3: 0
        }

        self.varasto_mock = Mock()
        self.varasto_mock.saldo.side_effect = self.saldot.get
        self.varasto_mock.hae_tuote.side_effect = self.tuotteet.get

        self.kauppa = Kauppa(
            self.varasto_mock,
            self.pankki_mock,
            self.viitegeneraattori_mock
        )

    def maksa_ostokset(self, *tuote_idt):
        self.kauppa.aloita_asiointi()
        for tuote_id in tuote_idt:
            self.kauppa.lisaa_koriin(tuote_id)
        self.kauppa.tilimaksu("pekka", "12345")

    def test_maksettaessa_ostos_pankin_metodia_tilisiirto_kutsutaan(self):
        self.maksa_ostokset(1)
        self.pankki_mock.tilisiirto.assert_called()

    def test_maksettaessa_ostos_pankin_metodia_tilisiirto_kutsutaan_oikein(self):
        self.maksa_ostokset(1)
        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", "33333-44455", 5
        )

    def test_pankin_metodia_tilisiirto_kutsutaan_oikein_kahdella_eri_tuotteella(self):
        self.maksa_ostokset(1, 2)
        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", ANY, "12345", ANY, 5 + 7
        )

    def test_pankin_metodia_tilisiirto_kutsutaan_oikein_kahdella_samalla_tuotteella(self):
        self.maksa_ostokset(1, 1)
        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", ANY, "12345", ANY, 5 + 5
        )

    def test_pankin_metodia_tilisiirto_kutsutaan_oikein_tuotteella_joka_on_loppu(self):
        self.maksa_ostokset(1, 3)
        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", ANY, "12345", ANY, 5 + 0
        )

    def test_uusi_asiointi_nollaa_edellisen_tiedot(self):
        self.maksa_ostokset(1)

        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("pekka", "12345")
        
        self.assertEqual(
            self.pankki_mock.tilisiirto.call_args_list,
            [
                call("pekka", 42, "12345", "33333-44455", 5),
                call("pekka", 42, "12345", "33333-44455", 7)
            ],
        )

    def test_jokaisella_maksutapahtumalla_on_uusi_viitenumero(self):
        self.maksa_ostokset(1)
        self.maksa_ostokset(2)

        self.assertEqual(self.viitegeneraattori_mock.uusi.call_count, 2)

    def test_poista_korista_palauttaa_tuotteen_varastoon(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.lisaa_koriin(2)

        self.kauppa.poista_korista(1)

        self.varasto_mock.palauta_varastoon.assert_called_once_with(
            self.tuotteet[1]
        )
        self.kauppa.tilimaksu("pekka", "12345")
        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", "33333-44455", 7
        )

    def test_tuotevertailu_hashaus_ja_merkkijonoesitys(self):
        tuote = self.tuotteet[1]

        self.assertEqual(tuote, Tuote(1, "toinen nimi", 99))
        self.assertEqual(hash(tuote), hash(1))
        self.assertEqual(str(tuote), "maito")

# This is a change 03

