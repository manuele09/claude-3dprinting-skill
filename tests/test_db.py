"""Test offline di strumenti/db.py: python3 -m unittest discover tests"""
import contextlib
import importlib.util
import io
import os
import shutil
import tempfile
import unittest
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
VID = "9-7Ky6kjXkk"
VID2 = "-abcdefghij"

SCHEDA = f"""---
argomento: Prova
sinonimi: [prova]
fonti: [{VID}]
regole: []
stato: bozza
---
# Prova

- **Fonti:** [nota](../fonti/youtube/{VID}.md)

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[D]** dedotto.

Il pezzo è pieno **[P]** [6:06](https://youtu.be/{VID}?t=366).

| Feature | Perché | Fonte |
|---|---|---|
| Cresta | carico in un punto | [P] [6:29](https://youtu.be/{VID}?t=389) |
"""

NOTA = f"""# Video di prova

- **Canale:** Canale
- **Contributi:** [prova](../../schede/prova.md)
"""

CATALOGO = f"""# Catalogo: https://www.youtube.com/@prova
Canale: Canale Prova
Note: canale di prova
Aggiornato: 2026-01-01

3 video lunghi, 2 playlist (Shorts esclusi).


## Design Tips (2)
https://www.youtube.com/playlist?list=PL1

- [How to design hinges](https://youtu.be/AAAAAAAAAAA) · 7:51
- [Profit from printing](https://youtu.be/BBBBBBBBBBB) · 9:00

## Shorts (1)
https://www.youtube.com/playlist?list=PL2

- [quick tip](https://youtu.be/CCCCCCCCCCC) · 0:45

## Tutti i video (dal più recente)

- [How to design hinges](https://youtu.be/AAAAAAAAAAA) · 7:51
- [Profit from printing](https://youtu.be/BBBBBBBBBBB) · 9:00
- [Snap fit #shorts](https://youtu.be/DDDDDDDDDDD) · 1:30
- [Strong hooks](https://youtu.be/{VID}) · 10:38
"""


def carica_db(repo):
    os.environ["DB_REPO"] = str(repo)
    spec = importlib.util.spec_from_file_location("db_test", RADICE / "strumenti" / "db.py")
    db = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(db)
    return db


def esegui(db, *argv):
    out = io.StringIO()
    codice = 0
    with contextlib.redirect_stdout(out):
        try:
            db.main(list(argv))
        except SystemExit as e:
            codice = e.code if isinstance(e.code, int) else (1 if e.code else 0)
            if isinstance(e.code, str):
                out.write(e.code)
    return codice, out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        for d in ("schede", "regole", "fonti/youtube", "fonti/cataloghi", "fonti/_media"):
            (self.dir / d).mkdir(parents=True)
        (self.dir / "schede/prova.md").write_text(SCHEDA)
        (self.dir / f"fonti/youtube/{VID}.md").write_text(NOTA)
        (self.dir / "fonti/cataloghi/prova.md").write_text(CATALOGO)
        self.db = carica_db(self.dir)
        self.db.registra(VID, "studiato", contributo="schede/prova", titolo="Strong hooks", canale="Canale Prova")
        self.db.scrivi_lacune({"previsti": ["cerniere"], "aperti": [], "colmati": []})
        self.db.scrivi_indice()

    def tearDown(self):
        shutil.rmtree(self.dir)


class TestVerifica(Base):
    def test_repo_coerente(self):
        codice, out = esegui(self.db, "verifica")
        self.assertEqual(codice, 0, out)

    def problemi(self, scheda=None, nota=None):
        if scheda is not None:
            (self.dir / "schede/prova.md").write_text(scheda)
        if nota is not None:
            (self.dir / f"fonti/youtube/{VID}.md").write_text(nota)
        self.db.scrivi_indice()
        return esegui(self.db, "verifica")

    def test_p_senza_minuto_in_paragrafo(self):
        codice, out = self.problemi(SCHEDA.replace(" [6:06](https://youtu.be/9-7Ky6kjXkk?t=366)", ""))
        self.assertEqual(codice, 1)
        self.assertIn("senza link al minuto", out)

    def test_t_incoerente(self):
        codice, out = self.problemi(SCHEDA.replace("t=366", "t=999"))
        self.assertIn("dovrebbe essere 366", out)

    def test_segnaposto(self):
        codice, out = self.problemi(SCHEDA + "\n<feature> da completare\n")
        self.assertIn("segnaposto", out)

    def test_nota_senza_rimando(self):
        codice, out = self.problemi(nota="# Video\n")
        self.assertIn("non rimanda a schede/prova.md", out)

    def test_frontmatter_e_fonti(self):
        codice, out = self.problemi(SCHEDA.replace(f"fonti: [{VID}]", "fonti: []"))
        self.assertIn("assente dal frontmatter", out)

    def test_indice_non_aggiornato(self):
        (self.dir / "INDICE.md").write_text("vecchio")
        codice, out = esegui(self.db, "verifica")
        self.assertIn("INDICE.md non è aggiornato", out)

    def test_scheda_modello_non_passa(self):
        shutil.copy(RADICE / "schede/_modello.md", self.dir / "schede/nuova.md")
        self.db.scrivi_indice()
        codice, out = esegui(self.db, "verifica")
        self.assertEqual(codice, 1)
        self.assertIn("schede/nuova.md", out)


class TestRegistro(Base):
    def test_note_con_a_capo_e_barre(self):
        self.db.registra(VID, "studiato", note="riga uno\nriga | due")
        reg = self.db.leggi_registro()
        self.assertEqual(reg[VID]["note"], "riga uno riga / due")
        self.assertEqual(len(reg), 1)

    def test_data_di_studio_conservata(self):
        reg = self.db.leggi_registro()
        reg[VID]["studiato"] = "2020-01-01"
        self.db.scrivi_registro(reg)
        self.db.registra(VID, "studiato", note="altra nota")
        self.assertEqual(self.db.leggi_registro()[VID]["studiato"], "2020-01-01")

    def test_studiato_senza_nota_rifiutato(self):
        codice, out = esegui(self.db, "registra", "AAAAAAAAAAA", "--stato", "studiato")
        self.assertNotEqual(codice, 0)
        self.assertIn("manca la nota", out)

    def test_scarto_per_argomento(self):
        esegui(self.db, "registra", "AAAAAAAAAAA", "--stato", "scartato", "--argomento", "molle", "--note", "solo cerniere")
        codice, out = esegui(self.db, "stato", "AAAAAAAAAAA")
        self.assertIn("scartato", out)
        self.assertIn("per molle", out)

    def test_id_che_inizia_con_trattino(self):
        codice, out = esegui(self.db, "registra", VID2, "--stato", "candidato", "--titolo", "T", "--canale", "C")
        self.assertEqual(codice, 0, out)
        self.assertIn(VID2, self.db.leggi_registro())


class TestRicerca(Base):
    def test_confini_di_parola(self):
        codice, out = esegui(self.db, "trova", "fit")
        self.assertNotIn("Profit", out)

    def test_playlist_e_stato(self):
        codice, out = esegui(self.db, "trova", "hook")
        self.assertIn("studiato", out)
        codice, out = esegui(self.db, "trova", "design", "tips")
        self.assertIn("How to design hinges", out)

    def test_max(self):
        codice, out = esegui(self.db, "trova", "design", "--max", "1")
        self.assertIn("altri 1 risultati", out)

    def test_shorts_esclusi(self):
        f = self.dir / "fonti/cataloghi/prova.md"
        self.db.scrivi_catalogo(self.db.leggi_catalogo(f), f)
        testo = f.read_text()
        self.assertNotIn("Snap fit #shorts", testo)
        self.assertNotIn("## Shorts", testo)
        self.assertIn("Canale: Canale Prova", testo)


class TestTrascrizione(Base):
    def test_da_vtt_toglie_ripetizioni(self):
        vtt = ("WEBVTT\n\n00:00:01.000 --> 00:00:02.000\nciao<00:00:01.500><c> mondo</c>\n\n"
               "00:00:02.000 --> 00:00:03.000\nciao mondo\nsecondo\n")
        self.assertEqual(self.db.da_vtt(vtt), [(1, "ciao mondo"), (2, "secondo")])

    def test_cita_e_tratto(self):
        d = self.dir / "fonti/_media" / VID
        d.mkdir(parents=True)
        (d / "trascrizione.json").write_text('[[0, "intro"], [366, "make it solid"], [400, "fat and chunky"]]')
        (d / "info.json").write_text('{"id": "%s", "title": "T", "channel": "C", "duration": 600, '
                                     '"upload_date": "20261120", "chapters": null}' % VID)
        codice, out = esegui(self.db, "cita", VID, "solid")
        self.assertIn(f"[6:06](https://youtu.be/{VID}?t=366)", out)
        codice, out = esegui(self.db, "trascrizione", VID, "--da", "6:00", "--a", "6:30")
        self.assertIn("make it solid", out)
        self.assertNotIn("chunky", out)


class TestArchivio(Base):
    def test_sottotitoli_e_video_dall_archivio(self):
        d = self.dir / "fonti/_media" / VID
        d.mkdir(parents=True)
        (d / f"video.en-orig.vtt").write_text("WEBVTT\n\n00:00:05.000 --> 00:00:06.000\ndall'archivio\n")
        (d / "video.mp4").write_bytes(b"x")
        cue, fonte = self.db.scarica_sottotitoli(VID, d)
        self.assertEqual(cue, [(5, "dall'archivio")])
        self.assertIn("archivio", fonte)
        self.assertEqual(self.db.video_locale(VID, d, 480, "1:00", "2:00"), (d / "video.mp4", 0.0))


class TestLacune(Base):
    def test_ciclo(self):
        esegui(self.db, "lacuna", "aggiungi", "molle", "--ricerche", "trova spring")
        lac = self.db.leggi_lacune()
        self.assertEqual(lac["aperti"][0][0], "molle")
        esegui(self.db, "lacuna", "colma", "molle", "--scheda", "schede/prova.md")
        lac = self.db.leggi_lacune()
        self.assertFalse(lac["aperti"])
        self.assertEqual(lac["colmati"][0][0], "molle")


if __name__ == "__main__":
    unittest.main()
