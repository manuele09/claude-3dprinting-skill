#!/usr/bin/env python3
"""Strumento della skill 3dprinting: fonti, registro, cataloghi, controlli e studio dei video.

Ogni passo meccanico della skill passa da qui, così Claude legge e scrive solo ciò che serve.
Lancialo dalla radice del repository: python3 strumenti/db.py <comando> [opzioni]
Senza rete funzionano: trova, stato, registra, nota (con info già scaricata), chiudi, lacuna,
indice, verifica, cita, controlla, trascrizione --indice/--da (se già scaricata).

Ricerca delle fonti
  trova <parole> [--max 15] [--nuovi]   nei cataloghi dei canali monitorati, con lo stato di ogni video
  cerca "<query>" [--n 10]              su tutto YouTube (Shorts esclusi), con lo stato
  stato <fonte>...                      stato nel registro (fonte = id YouTube, URL o web/<slug>)
  piano [--dettaglio]                   piano di studio per argomento (candidati, studiati, scartati)
  prossimo [--n 1] [--argomento A]      la prossima fonte da studiare in modo autonomo

Studio di un video (output in fonti/_media/<id>/, escluso da git)
  archivia <url>... [--studiati]        PRIMA di tutto: scarica una volta sola video 1080p con audio,
                                        sottotitoli, metadati completi, descrizione e miniatura;
                                        dopo, tutti i comandi qui sotto lavorano in locale
  info <url>                            titolo, durata, capitoli
  trascrizione <url> [--rigenera]       trascrizione inglese originale, con un minuto ogni ~30 s
  trascrizione <url> --indice           capitoli con il numero di parole (per scegliere cosa leggere)
  trascrizione <url> --da 7:19 --a 8:49 solo quel tratto
  cita <url> <parole>                   dove il video dice quelle parole, con il link al minuto pronto
  provini <url> [--ogni 5] [--da --a] [--scene]   fogli provini (36 fotogrammi l'uno)
  fotogrammi <url> --at 7:19,7:58 [--res 720] [--crop W:H:X:Y]

Scrittura del database
  nota <fonte> [--url --titolo --autore]   scheletro della nota in fonti/youtube/ o fonti/web/
  registra <fonte> --stato S [--argomento A] [--contributo C] [--note N]   aggiorna il registro
  chiudi <fonte> --contributo "schede/x; regole/y O1–O3" [--stato parziale] [--lacuna A]
                                         chiude uno studio: registro, nota, lacune, indice, verifica
  lacuna prevista|aggiungi|colma "<argomento>" [...]   aggiorna fonti/lacune.md
  indice                                rigenera INDICE.md da schede, regole, cataloghi e lacune
  verifica                              ogni conoscenza collegata alla sua fonte e viceversa

Canali
  catalogo <url-canale> <file.md> --nome "Nome" [--note "..."]   crea il catalogo di un canale
  aggiorna [--completo]                 video nuovi dei canali monitorati (incrementale)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

REPO = Path(os.environ.get("DB_REPO") or Path(__file__).resolve().parent.parent)
MEDIA = REPO / "fonti" / "_media"
CATALOGHI = REPO / "fonti" / "cataloghi"
REGISTRO = REPO / "fonti" / "registro.md"
LACUNE = REPO / "fonti" / "lacune.md"
NOTE_YT = REPO / "fonti" / "youtube"
NOTE_WEB = REPO / "fonti" / "web"
SCHEDE = REPO / "schede"
REGOLE = REPO / "regole"
INDICE = REPO / "INDICE.md"
YTDLP = ["yt-dlp", "--no-update", "--sleep-requests", "1"]
STATI = ("candidato", "studiato", "parziale", "scartato")
SEGNO = {"candidato": "○ candidato", "studiato": "✔ studiato", "parziale": "◐ parziale", "scartato": "✗ scartato"}
OGGI = date.today().isoformat


class Errore(Exception):
    pass


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)


# --- identificativi e tempi --------------------------------------------------------------------

def fonte_id(s):
    """id YouTube (11 caratteri) da URL o id; 'web/<slug>' per le fonti non YouTube."""
    s = s.strip()
    if s.startswith("web/"):
        if not re.fullmatch(r"web/[a-z0-9][a-z0-9-]*", s):
            raise Errore(f"slug web non valido: {s} (minuscole, cifre e trattini)")
        return s
    if re.fullmatch(r"[\w-]{11}", s):
        return s
    m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/|live/)([\w-]{11})", s)
    if not m:
        raise Errore(f"fonte non riconosciuta: {s}")
    return m.group(1)


def video_id(s):
    v = fonte_id(s)
    if v.startswith("web/"):
        raise Errore(f"{v}: comando valido solo per i video YouTube")
    return v


def nota_di(f):
    return NOTE_WEB / f"{f[4:]}.md" if f.startswith("web/") else NOTE_YT / f"{f}.md"


def cartella(v):
    d = MEDIA / video_id(v)
    d.mkdir(parents=True, exist_ok=True)
    return d


def hms(sec):
    if sec is None:
        return "?"
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"


def secondi(t):
    s = 0.0
    for p in str(t).split(":"):
        s = s * 60 + float(p)
    return s


def durata_s(d):
    """Durata da '12:34' (None se assente, es. 'NA' per live e premiere)."""
    return secondi(d) if re.fullmatch(r"\d+(:\d\d){0,2}", d or "") else None


def link_t(v, t):
    t = int(t)
    return f"[{hms(t)}](https://youtu.be/{v}?t={t})"


def e_short(durata, titolo, url=""):
    s = durata_s(durata)
    return "/shorts/" in url or "#short" in titolo.lower() or (s is not None and s <= 60)


def pulisci_cella(x):
    return re.sub(r"\s+", " ", (x or "").replace("|", "/")).strip()


# --- frontmatter --------------------------------------------------------------------------------

def frontmatter(testo):
    m = re.match(r"---\n(.*?)\n---\n", testo, re.S)
    if not m:
        return None
    fm = {}
    for l in m.group(1).splitlines():
        if ":" in l and not l.startswith("#"):
            k, v = l.split(":", 1)
            v = v.split(" #")[0].strip()
            fm[k.strip()] = [x.strip() for x in v[1:-1].split(",") if x.strip()] if v.startswith("[") else v
    return fm


# --- cataloghi ----------------------------------------------------------------------------------

def leggi_catalogo(f):
    cat = {"url": "", "nome": f.stem, "note": "", "aggiornato": "", "playlist": [], "video": []}
    sezione = None
    for l in f.read_text().splitlines():
        if l.startswith("# Catalogo: "):
            cat["url"] = l[12:].strip()
        elif l.startswith(("Canale: ", "Note: ", "Aggiornato: ")) and sezione is None:
            k, v = l.split(": ", 1)
            cat[{"Canale": "nome", "Note": "note", "Aggiornato": "aggiornato"}[k]] = v.strip()
        elif l.startswith("## "):
            titolo = re.sub(r" \(\d+\)$", "", l[3:])
            if titolo.startswith("Tutti i video"):
                sezione = cat["video"]
            else:
                pl = {"titolo": titolo, "id": "", "video": []}
                cat["playlist"].append(pl)
                sezione = pl["video"]
        elif l.startswith("https://www.youtube.com/playlist?list=") and cat["playlist"]:
            cat["playlist"][-1]["id"] = l.split("=", 1)[1]
        else:
            m = re.match(r"^- \[(.*)\]\(https://youtu\.be/([\w-]{11})\) · (\S+)$", l)
            if m and sezione is not None:
                sezione.append((m.group(2), m.group(3), m.group(1)))
    return cat


def filtra_shorts(cat):
    cat["video"] = [x for x in cat["video"] if not e_short(x[1], x[2])]
    tenute = []
    for pl in cat["playlist"]:
        pl["video"] = [x for x in pl["video"] if not e_short(x[1], x[2])]
        if pl["video"] and "short" not in pl["titolo"].lower():
            tenute.append(pl)
    cat["playlist"] = tenute
    return cat


def scrivi_catalogo(cat, f):
    filtra_shorts(cat)
    riga = lambda x: f"- [{x[2]}](https://youtu.be/{x[0]}) · {x[1]}"
    r = [f"# Catalogo: {cat['url']}", f"Canale: {cat['nome']}", f"Note: {cat['note']}",
         f"Aggiornato: {cat['aggiornato']}", "",
         f"{len(cat['video'])} video lunghi, {len(cat['playlist'])} playlist (Shorts esclusi).", ""]
    for pl in cat["playlist"]:
        r += ["", f"## {pl['titolo']} ({len(pl['video'])})", f"https://www.youtube.com/playlist?list={pl['id']}", ""]
        r += [riga(x) for x in pl["video"]]
    r += ["", "## Tutti i video (dal più recente)", ""] + [riga(x) for x in cat["video"]]
    f.write_text("\n".join(r) + "\n")


def tutti_i_cataloghi():
    return [(f, leggi_catalogo(f)) for f in sorted(CATALOGHI.glob("*.md"))]


def indice_video():
    """id -> {titolo, durata, canale, playlist[]} da tutti i cataloghi."""
    idx = {}
    for _, cat in tutti_i_cataloghi():
        for pl in cat["playlist"] + [{"titolo": None, "video": cat["video"]}]:
            for v, d, t in pl["video"]:
                e = idx.setdefault(v, {"titolo": t, "durata": d, "canale": cat["nome"], "playlist": []})
                if pl["titolo"] and pl["titolo"] not in e["playlist"]:
                    e["playlist"].append(pl["titolo"])
    return idx


def flat(url, campi="%(id)s\t%(duration_string)s\t%(title)s", extra=()):
    out = run(YTDLP + ["--flat-playlist", *extra, "--print", campi, url]).stdout
    return [l.split("\t") for l in out.splitlines() if l.strip()]


def scarica_catalogo(url, nome, note):
    base = url.rstrip("/")
    cat = {"url": base, "nome": nome, "note": note, "aggiornato": OGGI(), "playlist": []}
    cat["video"] = [tuple(x) for x in flat(base + "/videos")]
    try:
        playlist = flat(base + "/playlists", "%(id)s\t%(playlist_count)s\t%(title)s")
    except subprocess.CalledProcessError:
        playlist = []
        print(f"  {nome}: nessuna scheda playlist", file=sys.stderr)
    for pid, _, titolo in playlist:
        try:
            cat["playlist"].append({"titolo": titolo, "id": pid,
                                    "video": [tuple(x) for x in flat(f"https://www.youtube.com/playlist?list={pid}")]})
        except subprocess.CalledProcessError:
            print(f"  {nome}: playlist non leggibile, saltata: {titolo}", file=sys.stderr)
    return cat


def cmd_catalogo(a):
    f = Path(a.out)
    cat = scarica_catalogo(a.url, a.nome, a.note or "")
    scrivi_catalogo(cat, f)
    print(f"scritto {f}: {len(cat['video'])} video, {len(cat['playlist'])} playlist. Ora lancia `indice`.")


def cmd_aggiorna(a):
    prima = set(indice_video())
    for f, cat in tutti_i_cataloghi():
        try:
            if a.completo:
                nuovo = scarica_catalogo(cat["url"], cat["nome"], cat["note"])
            else:  # incrementale: solo i video più recenti, fino al primo già noto
                noti = {x[0] for x in cat["video"]}
                recenti = [tuple(x) for x in flat(cat["url"] + "/videos", extra=["--playlist-items", "1-40"])]
                aggiunti = []
                for x in recenti:
                    if x[0] in noti:
                        break
                    aggiunti.append(x)
                nuovo = dict(cat, video=aggiunti + cat["video"], aggiornato=OGGI())
            scrivi_catalogo(nuovo, f)
        except subprocess.CalledProcessError as e:
            print(f"{cat['nome']}: aggiornamento fallito, catalogo invariato ({(e.stderr or '').strip()[-200:]})",
                  file=sys.stderr)
    reg, dopo = leggi_registro(), indice_video()
    nuovi = [(v, e) for v, e in dopo.items() if v not in prima]
    print(f"{len(nuovi)} video nuovi:" if nuovi else "nessun video nuovo")
    for v, e in nuovi:
        print(f"{e['durata']:>8}  {e['canale'][:18]:<18}  {e['titolo']}  https://youtu.be/{v}")
    scrivi_indice()
    if not a.completo:
        print("(incrementale: playlist non aggiornate; `aggiorna --completo` una volta al mese)")


# --- registro -----------------------------------------------------------------------------------

CAMPI = ("fonte", "canale", "titolo", "stato", "studiato", "aggiornato", "argomento", "contributo", "note")
INTESTAZIONE = """# Registro delle fonti

Una riga per ogni fonte valutata. **candidato**: da valutare (citato da un'altra fonte o proposto);
**studiato**: conoscenza estratta, nota in `youtube/<id>.md` o `web/<slug>.md`; **parziale**:
studiato in parte, la nota dice cosa manca; **scartato**: valutato e non utile. Se la colonna
Argomento è piena, lo scarto vale solo per quell'argomento. I video dei cataloghi che non compaiono
qui non sono mai stati valutati. Si aggiorna con `strumenti/db.py registra` o `chiudi`, non a mano.

| Fonte | Canale | Titolo | Stato | Studiato | Aggiornato | Argomento | Contributo | Note |
|---|---|---|---|---|---|---|---|---|
"""


def leggi_registro():
    reg = {}
    if REGISTRO.exists():
        for l in REGISTRO.read_text().splitlines():
            m = re.match(r"^\| \[((?:web/)?[\w-]+)\]", l)
            if m:
                c = [x.strip() for x in l.strip()[1:-1].split(" | ")]
                if len(c) == len(CAMPI):
                    reg[m.group(1)] = dict(zip(CAMPI, c), fonte=m.group(1))
    return reg


def scrivi_registro(reg):
    righe = []
    ordine = {s: i for i, s in enumerate(("studiato", "parziale", "candidato", "scartato"))}
    for f, r in sorted(reg.items(), key=lambda kv: (ordine[kv[1]["stato"]], kv[1]["canale"], kv[1]["titolo"])):
        nota = nota_di(f)
        dest = nota.relative_to(REGISTRO.parent).as_posix() if nota.exists() else (
            f"https://youtu.be/{f}" if not f.startswith("web/") else "")
        celle = [f"[{f}]({dest})"] + [pulisci_cella(r.get(k, "")) for k in CAMPI[1:]]
        righe.append("| " + " | ".join(celle) + " |")
    REGISTRO.write_text(INTESTAZIONE + "\n".join(righe) + "\n")


def stato_breve(reg, f):
    r = reg.get(f)
    if not r:
        return "· mai valutato"
    s = SEGNO[r["stato"]] + f" {r['studiato'] or r['aggiornato']}"
    if r["stato"] in ("scartato", "candidato"):
        dett = "; ".join(x for x in (r["argomento"] and f"per {r['argomento']}", r["note"]) if x)
    else:
        dett = r["contributo"]
    return s + (f" ({dett})" if dett else "")


def registra(f, stato, argomento=None, contributo=None, note=None, titolo=None, canale=None, forza=False):
    reg = leggi_registro()
    r = reg.get(f)
    if not r:
        if not (titolo and canale) and not f.startswith("web/"):
            e = indice_video().get(f)
            if e:
                titolo, canale = titolo or e["titolo"], canale or e["canale"]
            else:
                m = metadati(f)
                titolo, canale = titolo or m["title"], canale or m["channel"]
        if not titolo:
            raise Errore(f"{f}: serve --titolo (e --canale/--autore) per una fonte nuova fuori dai cataloghi")
        r = {k: "" for k in CAMPI} | {"fonte": f, "titolo": titolo, "canale": canale or ""}
    if stato in ("studiato", "parziale"):
        if not nota_di(f).exists() and not forza:
            raise Errore(f"manca la nota {nota_di(f).relative_to(REPO)}: creala con `nota {f}` "
                         f"prima di registrare come {stato}")
        if not r["studiato"]:
            r["studiato"] = OGGI()
    r.update(stato=stato, aggiornato=OGGI())
    for k, v in (("argomento", argomento), ("contributo", contributo), ("note", note)):
        if v is not None:
            r[k] = pulisci_cella(v)
    reg[f] = r
    scrivi_registro(reg)
    return reg


def cmd_registra(a):
    f = fonte_id(a.fonte)
    reg = registra(f, a.stato, a.argomento, a.contributo, a.note, a.titolo, a.canale, a.forza)
    print(f"{f}: {stato_breve(reg, f)}")


def cmd_stato(a):
    reg, idx = leggi_registro(), indice_video()
    for s in a.fonte:
        f = fonte_id(s)
        t = (reg.get(f) or {}).get("titolo") or idx.get(f, {}).get("titolo", "(fuori dai cataloghi)")
        nota = nota_di(f)
        print(f"{f}  {t}\n   {stato_breve(reg, f)}"
              + (f"\n   nota: {nota.relative_to(REPO)}" if nota.exists() else ""))


# --- piano di studio ----------------------------------------------------------------------------

def priorita(r):
    m = re.match(r"P(\d)", r.get("note", ""))
    return int(m.group(1)) if m else 9


def cmd_piano(a):
    """Riepilogo per argomento: fonti candidate, studiate, scartate."""
    reg = leggi_registro()
    per = {}
    for f, r in reg.items():
        arg = r["argomento"] or "(senza argomento)"
        per.setdefault(arg, {"candidato": [], "studiato": [], "parziale": [], "scartato": []})[r["stato"]].append(r)
    righe = []
    for arg, g in per.items():
        p_min = min([priorita(r) for r in g["candidato"]] or [9])
        righe.append((p_min, arg, g))
    for p_min, arg, g in sorted(righe, key=lambda x: (x[0], x[1])):
        prossime = sorted(g["candidato"], key=priorita)
        print(f"{arg:<28} da studiare {len(g['candidato']):>3} (P1 {sum(priorita(r) == 1 for r in prossime)})"
              f" · studiati {len(g['studiato']) + len(g['parziale'])} · scartati {len(g['scartato'])}")
        if a.dettaglio:
            for r in prossime:
                print(f"    {r['note'][:2]}  {r['fonte']}  {r['canale'][:14]:<14} {r['titolo'][:70]}")


# argomenti del piano che hanno già un file diverso da schede/<argomento>.md
DESTINAZIONE = {"orientamento-e-resistenza": "regole/orientamento-e-carichi.md"}
IMPOSTAZIONI = {"slicer-impostazioni", "qualita-superficiale", "calibrazione", "difetti-di-stampa",
                "finitura-post-stampa", "materiali", "costo-e-velocita", "deformazione-e-warping"}


def cmd_prossimo(a):
    """La prossima fonte del piano: priorità più alta; a parità, l'argomento già avviato e il canale più tecnico."""
    reg = leggi_registro()
    avviati = {r["argomento"] for r in reg.values() if r["stato"] in ("studiato", "parziale")}
    candidati = [r for r in reg.values() if r["stato"] == "candidato" and priorita(r) < 9
                 and (not a.argomento or r["argomento"] == a.argomento)]
    if not candidati:
        print("nessun candidato nel piano")
        return
    candidati.sort(key=lambda r: (priorita(r), r["argomento"] not in avviati, r["argomento"], r["fonte"]))
    for r in candidati[:a.n]:
        dest = DESTINAZIONE.get(r["argomento"], f"schede/{r['argomento']}.md")
        modello = "_modello-impostazioni.md" if r["argomento"] in IMPOSTAZIONI else "_modello.md"
        stato = "esiste: integralo" if (REPO / dest).exists() else f"nuovo, da schede/{modello}"
        print(f"{r['fonte']}  P{priorita(r)}  [{r['argomento']}]  {r['canale']} — {r['titolo']}\n"
              f"   https://youtu.be/{r['fonte']}  · destinazione: {dest} ({stato})")
        altri = [f"schede/{x.name}" for x in sorted(SCHEDE.glob(f"{r['argomento']}-*.md"))]
        if altri:
            print(f"   file collegati dello stesso argomento: {', '.join(altri)} (scegli quello giusto)")


# --- ricerca ------------------------------------------------------------------------------------

def cmd_trova(a):
    parole = [p.lower() for p in a.parole]
    pat = [re.compile(r"\b" + re.escape(p), re.I) for p in parole]
    reg, idx = leggi_registro(), indice_video()
    trovati = []
    for v, e in idx.items():
        testo_pl = " ".join(e["playlist"])
        if not all(p.search(e["titolo"]) or p.search(testo_pl) for p in pat):
            continue
        punti = sum(3 for p in pat if p.search(e["titolo"])) + sum(1 for p in pat if p.search(testo_pl))
        punti += 1 if re.search(r"design|cad|engineer", testo_pl, re.I) else 0
        r = reg.get(v)
        if a.nuovi and r and r["stato"] in ("studiato", "scartato"):
            continue
        priorita = {"studiato": 0, "parziale": 1, "candidato": 2}.get(r["stato"] if r else "", 3)
        trovati.append((priorita, -punti, v, e))
    trovati.sort(key=lambda x: x[:2])
    if not trovati:
        print("nessun video nei cataloghi: prova sinonimi in inglese, poi `cerca` su YouTube")
    for _, _, v, e in trovati[:a.max]:
        pl = f"  [{'; '.join(e['playlist'][:2])}]" if e["playlist"] else ""
        print(f"{e['durata']:>8}  {e['canale'][:16]:<16}  {e['titolo']}  https://youtu.be/{v}{pl}\n"
              f"          {stato_breve(reg, v)}")
    if len(trovati) > a.max:
        print(f"… altri {len(trovati) - a.max} risultati: restringi le parole o usa --max")


def cmd_cerca(a):
    reg, idx = leggi_registro(), indice_video()
    canali = {c["nome"] for _, c in tutti_i_cataloghi()}
    for v, d, ch, t, url in flat(f"ytsearch{a.n}:{a.query}",
                                 "%(id)s\t%(duration_string)s\t%(channel)s\t%(title)s\t%(url)s"):
        if e_short(d, t, url):
            continue
        mon = " ★" if ch in canali or v in idx else ""
        print(f"{d:>8}  {ch[:22]:<22}{mon}  {t}  https://youtu.be/{v}\n          {stato_breve(reg, v)}")
    print("(★ = canale monitorato)")


# --- info e note --------------------------------------------------------------------------------

def metadati(v):
    d = cartella(v)
    f = d / "info.json"
    if not f.exists():
        completo = d / "video.info.json"
        j = json.loads(completo.read_text() if completo.exists() else
                       run(YTDLP + ["-J", "--skip-download", f"https://youtu.be/{video_id(v)}"]).stdout)
        keep = {k: j.get(k) for k in ("id", "title", "channel", "duration", "upload_date", "chapters", "webpage_url")}
        f.write_text(json.dumps(keep, indent=1, ensure_ascii=False))
    return json.loads(f.read_text())


def data_iso(d):
    return f"{d[:4]}-{d[4:6]}-{d[6:]}" if d and re.fullmatch(r"\d{8}", d) else (d or "?")


def cmd_info(a):
    m = metadati(a.video)
    print(f"# {m['title']}\n- Canale: {m['channel']}\n- Durata: {hms(m['duration'])}\n"
          f"- Pubblicato: {data_iso(m['upload_date'])}\n- Link: https://youtu.be/{m['id']}\n\n## Capitoli")
    for c in m.get("chapters") or []:
        print(f"- {hms(c['start_time'])} {c['title']}")
    if not m.get("chapters"):
        print("(nessun capitolo)")


def cmd_nota(a):
    f = fonte_id(a.fonte)
    nota = nota_di(f)
    if nota.exists():
        raise Errore(f"{nota.relative_to(REPO)} esiste già")
    nota.parent.mkdir(parents=True, exist_ok=True)
    if f.startswith("web/"):
        if not (a.url and a.titolo):
            raise Errore("per una fonte web servono --url e --titolo (e --autore)")
        testa = [f"# {a.titolo}", "", f"- **Autore:** {a.autore or '?'}", f"- **Link:** {a.url}",
                 "- **Pubblicato:** <data>", f"- **Studiato il:** {OGGI()}", "- **Contributi:** (li scrive `chiudi`)",
                 "", "## Struttura", "", "| Sezione / pagina | Contenuto |", "|---|---|", "| | |"]
    else:
        m = metadati(f)
        cap = m.get("chapters") or []
        testa = [f"# {m['title']}", "", f"- **Canale:** {m['channel']}", f"- **Link:** https://youtu.be/{f}",
                 f"- **Durata:** {hms(m['duration'])}", f"- **Pubblicato:** {data_iso(m['upload_date'])}",
                 f"- **Studiato il:** {OGGI()}", "- **CAD nel video:** <software, o \"nessuna schermata CAD\">",
                 "- **Contributi:** (li scrive `chiudi`)", "", "## Struttura", "",
                 "<Dove inizia e finisce la versione finale; cosa sono gli altri tratti.>", "",
                 "| Tratto | Contenuto |", "|---|---|"]
        testa += [f"| {link_t(f, c['start_time'])} {c['title']} | |" for c in cap] or ["| | |"]
    testa += ["", "## Note", "", "- <schermate CAD, numeri detti, cosa manca se lo studio è parziale>", ""]
    nota.write_text("\n".join(testa))
    print(f"scritto {nota.relative_to(REPO)}: completa i campi tra <>")


# --- archivio locale -----------------------------------------------------------------------------

def archiviato(v):
    return (MEDIA / v / "video.mp4").exists()


def archivia(v, rigenera=False):
    """Una sola sessione di download con tutto ciò che serve per non chiedere più nulla a YouTube."""
    d = cartella(v)
    if archiviato(v) and not rigenera:
        return False
    try:
        run(YTDLP + ["--ignore-errors",
                     "-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/b[height<=1080]",
                     "--merge-output-format", "mp4", "--write-info-json", "--write-subs", "--write-auto-subs",
                     "--sub-langs", "en-orig,en,en-US,en-GB", "--sub-format", "vtt",
                     "--write-thumbnail", "--convert-thumbnails", "jpg",
                     "-o", str(d / "video.%(ext)s"), f"https://youtu.be/{v}"])
    except subprocess.CalledProcessError as e:
        if not (d / "video.mp4").exists():
            raise
        print(f"{v}: archiviato con avvisi: {(e.stderr or '').strip()[-200:]}", file=sys.stderr)
    if not (d / "video.mp4").exists():
        raise Errore(f"{v}: video non scaricato")
    info = json.loads((d / "video.info.json").read_text())
    (d / "descrizione.txt").write_text(info.get("description") or "")
    if not (d / "info.json").exists():
        metadati(v)
    file = sorted(x.name for x in d.glob("video.*"))
    (d / "archivio.json").write_text(json.dumps({"archiviato": OGGI(), "file": file}, indent=1))
    return True


def cmd_archivia(a):
    reg = leggi_registro()
    ids = [video_id(x) for x in a.video]
    if a.studiati:
        ids += [f for f, r in reg.items() if r["stato"] in ("studiato", "parziale") and not f.startswith("web/")]
    for v in dict.fromkeys(ids):
        fatto = archivia(v, a.rigenera)
        d = MEDIA / v
        mb = sum(x.stat().st_size for x in d.glob("video.*")) / 1e6
        sub = [x.name.split(".")[1] for x in d.glob("video.*.vtt")]
        print(f"{v}: {'archiviato' if fatto else 'già in archivio'} · {mb:.0f} MB · sottotitoli {', '.join(sub) or 'nessuno'}")


# --- trascrizione -------------------------------------------------------------------------------

def da_vtt(testo):
    """Cue (inizio in s, testo) da un VTT, togliendo tag e righe ripetute dei sottotitoli automatici."""
    cue, ultimo = [], None
    for blocco in re.split(r"\n\n+", testo):
        m = re.search(r"(\d+):(\d\d):(\d\d)\.\d+ -->", blocco)
        if not m:
            continue
        t = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
        for riga in blocco.splitlines()[1:]:
            riga = re.sub(r"<[^>]+>", "", riga).strip()
            if riga and "-->" not in riga and riga != ultimo:
                cue.append((t, riga))
                ultimo = riga
    return cue


def scarica_sottotitoli(v, d, rigenera=False):
    for lingua in ("en-orig", "en", "en-US", "en-GB"):  # sottotitoli dell'archivio: nessuna richiesta
        f = d / f"video.{lingua}.vtt"
        if f.exists():
            return da_vtt(f.read_text()), f"archivio ({lingua})"
    for f in sorted(d.glob("sub.*.vtt")):
        if not rigenera:
            return da_vtt(f.read_text()), f"yt-dlp ({f.suffixes[0][1:]}, in cache)"
    for lingua in ("en-orig", "en"):
        for f in d.glob("sub.*.vtt"):
            f.unlink()
        try:
            run(YTDLP + ["--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs", lingua,
                         "--sub-format", "vtt", "-o", str(d / "sub"), f"https://youtu.be/{v}"])
        except subprocess.CalledProcessError as e:
            errore = (e.stderr or "").strip()[-300:]
            if "429" in errore:
                print("yt-dlp: 429 Too Many Requests, provo l'altra strada", file=sys.stderr)
            continue
        vtt = sorted(d.glob("sub.*.vtt"))
        if vtt:
            return da_vtt(vtt[0].read_text()), f"yt-dlp ({lingua})"
    if shutil.which("uvx"):  # altra strada verso YouTube, utile se yt-dlp riceve 429
        try:
            out = run(["uvx", "--from", "youtube-transcript-api", "youtube_transcript_api",
                       v, "--languages", "en", "--format", "json"]).stdout
            dati = json.loads(out)[0]
            return [(int(x["start"]), x["text"].replace("\n", " ")) for x in dati], "youtube-transcript-api (en)"
        except (subprocess.CalledProcessError, json.JSONDecodeError, IndexError):
            pass
    whisper = shutil.which("whisper") or shutil.which("faster-whisper")
    raise Errore("nessun sottotitolo inglese raggiungibile (assente, oppure YouTube blocca con 429: riprova più tardi).\n"
                 "Se il video non ha sottotitoli: studialo solo dalle immagini e registralo `--stato parziale "
                 "--note \"solo immagini, senza trascrizione\"`; "
                 + ("oppure trascrivi l'audio in locale con " + whisper if whisper else
                    "oppure, solo con il consenso dell'utente, installa Whisper e trascrivi l'audio in locale"))


def carica_cue(v, rigenera=False):
    d = cartella(v)
    f = d / "trascrizione.json"
    if f.exists() and not rigenera:
        return [tuple(x) for x in json.loads(f.read_text())]
    cue, fonte = scarica_sottotitoli(v, d, rigenera)
    f.write_text(json.dumps(cue))
    m = metadati(v)
    capitoli = m.get("chapters") or [{"start_time": 0, "title": m["title"]}]
    righe = [f"# Trascrizione: {m['title']}", "", f"Fonte: {fonte}. Contenuto di terzi: solo uso locale.", ""]
    i = 0
    for k, c in enumerate(capitoli):
        fine = capitoli[k + 1]["start_time"] if k + 1 < len(capitoli) else 10 ** 9
        righe += [f"## [{hms(c['start_time'])}] {c['title']}", ""]
        par, ultimo_segno = [], -999
        while i < len(cue) and cue[i][0] < fine:
            t, testo = cue[i]
            if t - ultimo_segno >= 30:
                if par:
                    righe.append(" ".join(par))
                par, ultimo_segno = [f"[{hms(t)}]"], t
            par.append(testo)
            i += 1
        if par:
            righe.append(" ".join(par))
        righe.append("")
    (d / "trascrizione.md").write_text("\n".join(righe))
    print(f"trascrizione: {len(cue)} righe da {fonte}", file=sys.stderr)
    return cue


def cmd_trascrizione(a):
    v = video_id(a.video)
    cue = carica_cue(v, a.rigenera)
    m = metadati(v)
    if a.indice:
        capitoli = m.get("chapters") or [{"start_time": 0, "title": m["title"]}]
        for k, c in enumerate(capitoli):
            fine = capitoli[k + 1]["start_time"] if k + 1 < len(capitoli) else 10 ** 9
            parole = sum(len(t.split()) for s, t in cue if c["start_time"] <= s < fine)
            print(f"{hms(c['start_time']):>7}  {parole:>5} parole  {c['title']}")
        print(f"totale {sum(len(t.split()) for _, t in cue)} parole (~{sum(len(t.split()) for _, t in cue) * 4 // 3} token)")
        return
    if a.da or a.a:
        da, fino = secondi(a.da or 0), secondi(a.a) if a.a else 10 ** 9
        par, ultimo = [], -999
        for t, testo in cue:
            if da <= t <= fino:
                if t - ultimo >= 30:
                    par.append(f"\n[{hms(t)}]")
                    ultimo = t
                par.append(testo)
        print(" ".join(par).strip())
        return
    print(f"fonti/_media/{v}/trascrizione.md ({len(cue)} righe). Prima `--indice`, poi leggi solo i tratti utili con --da/--a.")


def cmd_cita(a):
    v = video_id(a.video)
    cue = carica_cue(v)
    pat = [re.compile(r"\b" + re.escape(p), re.I) for p in a.parole]
    trovati, i = [], 0
    while i < len(cue):  # finestre di 4 righe
        finestra = " ".join(t for _, t in cue[i:i + 4])
        if all(p.search(finestra) for p in pat):
            # la riga della finestra che contiene più parole cercate (a parità, la prima)
            j = max(range(i, min(i + 4, len(cue))), key=lambda k: (sum(1 for p in pat if p.search(cue[k][1])), -k))
            trovati.append(j)
            i += 4
        else:
            i += 1
    if not trovati:
        print("nessuna occorrenza: se la cosa non è detta, nella scheda è [V] (se si vede) o [D]")
    for i in trovati[:a.max]:
        contesto = " ".join(t for _, t in cue[max(0, i - 1):i + 5])
        print(f"{link_t(v, cue[i][0])}  …{contesto}…")


def cmd_controlla(a):
    """Affianca ogni [P]/[V] con link al testo detto in quel punto, per giudicare se è vero."""
    visti = set()
    for f in a.file:
        for n, l in enumerate(Path(f).read_text().splitlines(), 1):
            if not re.search(r"\[[PV]\]", l):
                continue
            for v, t in re.findall(r"youtu\.be/([\w-]{11})\?t=(\d+)", l):
                if (a.fonte and v != a.fonte) or (v, t) in visti:
                    continue
                visti.add((v, t))
                js = MEDIA / v / "trascrizione.json"
                senza_url = re.sub(r"\(https?://[^)]+\)", "", l)
                print(f"{f}:{n}  {senza_url.strip()[:90]}")
                if not js.exists():
                    print(f"   {v}@{hms(t)}: trascrizione non in locale (`trascrizione {v}`)")
                    continue
                cue = json.loads(js.read_text())
                testo = " ".join(x for s, x in cue if int(t) - 5 <= s <= int(t) + a.secondi)
                print(f"   {v}@{hms(t)}: {testo[:a.caratteri]}")


# --- provini e fotogrammi -----------------------------------------------------------------------

def video_locale(v, d, altezza=480, da=None, fino=None):
    if (d / "video.mp4").exists():  # video archiviato: nessuna richiesta
        return d / "video.mp4", 0.0
    if da is None and fino is None:
        f = d / f"video_{altezza}p.mp4"
        if not f.exists():
            run(YTDLP + ["-f", f"bv*[height<={altezza}][ext=mp4]+ba[ext=m4a]/b[height<={altezza}]",
                         "--merge-output-format", "mp4", "-o", str(f), f"https://youtu.be/{v}"])
        return f, 0.0
    intero = d / f"video_{altezza}p.mp4"
    if intero.exists():
        return intero, 0.0
    da, fino = secondi(da or 0), secondi(fino) if fino else 10 ** 6
    f = d / f"tratto_{int(da)}_{int(fino)}_{altezza}p.mp4"
    if not f.exists():
        run(YTDLP + ["-f", f"bv*[height<={altezza}][ext=mp4][protocol=https]/bv*[height<={altezza}][protocol=https]",
                     "--download-sections", f"*{da}-{fino}", "-o", str(f), f"https://youtu.be/{v}"])
    return f, da


def cmd_provini(a):
    v = video_id(a.video)
    d = cartella(v)
    sorgente, offset = video_locale(v, d, 480, a.da, a.a)
    out = d / "provini"
    out.mkdir(exist_ok=True)
    for f in out.glob("*.jpg"):
        f.unlink()
    finestra = []
    if offset == 0 and (a.da or a.a):  # video intero già in locale: taglia con ffmpeg
        finestra = ["-ss", str(secondi(a.da or 0))] + (["-to", str(secondi(a.a))] if a.a else [])
        offset = secondi(a.da or 0)
    scelta = "select='gt(scene\\,0.25)'," if a.scene else f"fps=1/{a.ogni},"
    filtro = (f"{scelta}scale=320:-1,"
              f"drawtext=text='%{{pts\\:hms\\:{offset}}}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,"
              "tile=6x6")
    run(["ffmpeg", "-loglevel", "error", "-y", *finestra, "-i", str(sorgente), "-vf", filtro,
         "-fps_mode", "vfr", str(out / "foglio_%02d.jpg")])
    fogli = sorted(out.glob("*.jpg"))
    for f in fogli:
        print(f)
    print(f"{len(fogli)} fogli; il minuto è stampato su ogni fotogramma"
          + (" (un fotogramma per cambio di scena)" if a.scene else f" (uno ogni {a.ogni} s)"))


def estrai(sorgente, ss, dest, crop):
    vf = ["-vf", f"crop={crop}"] if crop else []
    run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", str(sorgente), "-frames:v", "1", *vf, str(dest)])
    print(dest)


def cmd_fotogrammi(a):
    v = video_id(a.video)
    d = cartella(v)
    out = d / "fotogrammi"
    out.mkdir(exist_ok=True)
    for t in [x.strip() for x in a.at.split(",") if x.strip()]:
        s = secondi(t)
        nome = out / f"t{t.replace(':', 'm')}_{a.res}p.png"
        if (d / "video.mp4").exists():
            estrai(d / "video.mp4", s, nome, a.crop)
        elif a.res > 480:  # solo pochi secondi attorno all'istante, alla risoluzione richiesta
            inizio = max(0.0, s - 4)
            clip = d / f"clip_{a.res}p_{int(s)}.mp4"
            if not clip.exists() or clip.stat().st_size < 10_000:
                run(YTDLP + ["-f", f"bv*[height<={a.res}][ext=mp4][protocol=https]/bv*[height<={a.res}][protocol=https]",
                             "--download-sections", f"*{inizio}-{s + 4}", "-o", str(clip), f"https://youtu.be/{v}"])
            estrai(clip, s - inizio, nome, a.crop)
        else:
            sorgente, offset = video_locale(v, d, 480, max(0.0, s - 4), s + 4)
            estrai(sorgente, s - offset, nome, a.crop)


# --- lacune -------------------------------------------------------------------------------------

LACUNE_TESTA = """# Argomenti mancanti

Una sola lista per tutto ciò che il database non copre ancora. Si aggiorna con
`strumenti/db.py lacuna`, non a mano.

- **Previsti:** argomenti che ci si aspetta di dover coprire, mai cercati.
- **Aperti:** cercati senza trovare una fonte adatta, o l'utente ha scelto di non studiarne una.
  Prima di cercare di nuovo, leggi le ricerche già fatte e prova query, sinonimi o canali diversi.
- **Colmati:** ora hanno una scheda.
"""


def leggi_lacune():
    lac = {"previsti": [], "aperti": [], "colmati": []}
    sez = None
    if LACUNE.exists():
        for l in LACUNE.read_text().splitlines():
            if l.startswith("## "):
                sez = {"## Previsti": "previsti", "## Aperti": "aperti", "## Colmati": "colmati"}.get(l.strip())
            elif sez == "previsti" and l.startswith("- "):
                lac["previsti"].append(l[2:].strip())
            elif sez in ("aperti", "colmati") and l.startswith("| ") and not l.startswith(("| Argomento", "|---")):
                lac[sez].append([x.strip() for x in l.strip()[1:-1].split(" | ")])
    return lac


def scrivi_lacune(lac):
    r = [LACUNE_TESTA, "## Previsti", ""] + [f"- {x}" for x in lac["previsti"]]
    r += ["", "## Aperti", "", "| Argomento | Data | Ricerche fatte | Esito | Come si è proceduto |", "|---|---|---|---|---|"]
    r += ["| " + " | ".join(x) + " |" for x in lac["aperti"]]
    r += ["", "## Colmati", "", "| Argomento | Colmato il | Scheda |", "|---|---|---|"]
    r += ["| " + " | ".join(x) + " |" for x in lac["colmati"]]
    LACUNE.write_text("\n".join(r) + "\n")


def colma_lacuna(arg, scheda):
    lac = leggi_lacune()
    chiave = arg.lower()
    trovata = any(x.lower().startswith(chiave) for x in lac["previsti"]) or any(x[0].lower() == chiave for x in lac["aperti"])
    lac["previsti"] = [x for x in lac["previsti"] if not x.lower().startswith(chiave)]
    lac["aperti"] = [x for x in lac["aperti"] if x[0].lower() != chiave]
    lac["colmati"].append([pulisci_cella(arg), OGGI(), f"[{Path(scheda).stem}](../{scheda})"])
    scrivi_lacune(lac)
    return trovata


def cmd_lacuna(a):
    lac = leggi_lacune()
    if a.azione == "prevista":
        lac["previsti"].append(pulisci_cella(a.argomento))
        scrivi_lacune(lac)
    elif a.azione == "aggiungi":
        lac["previsti"] = [x for x in lac["previsti"] if not x.lower().startswith(a.argomento.lower())]
        lac["aperti"] = [x for x in lac["aperti"] if x[0].lower() != a.argomento.lower()]
        lac["aperti"].append([pulisci_cella(x) for x in (a.argomento, OGGI(), a.ricerche or "", a.esito or "", a.procedura or "")])
        scrivi_lacune(lac)
    else:
        if not a.scheda:
            raise Errore("lacuna colma vuole --scheda schede/<file>.md")
        if not colma_lacuna(a.argomento, a.scheda):
            print(f"(\"{a.argomento}\" non era tra previsti o aperti: aggiunto comunque tra i colmati)")
    scrivi_indice()
    print(f"aggiornato {LACUNE.relative_to(REPO)}")


# --- indice -------------------------------------------------------------------------------------

def conoscenze():
    return sorted(SCHEDE.glob("[!_]*.md")) + sorted(REGOLE.glob("[!_]*.md"))


def genera_indice():
    reg = leggi_registro()
    nome_fonte = lambda f: f"{reg[f]['canale']} {f}" if f in reg else f
    r = ["# Indice", "",
         "Generato da `strumenti/db.py indice`: non modificarlo a mano. Cerca per argomento o sinonimo,",
         "poi apri **solo** i file che servono.", "",
         "Storico delle fonti: [fonti/registro.md](fonti/registro.md) · "
         "Argomenti mancanti: [fonti/lacune.md](fonti/lacune.md)", "",
         "## Schede (per argomento)", "", "| Argomento | Sinonimi | File | Fonti | Stato |", "|---|---|---|---|---|"]
    for f in sorted(SCHEDE.glob("[!_]*.md")):
        fm = frontmatter(f.read_text()) or {}
        r.append(f"| {fm.get('argomento', f.stem)} | {', '.join(fm.get('sinonimi', []))} | "
                 f"[schede/{f.name}](schede/{f.name}) | {', '.join(map(nome_fonte, fm.get('fonti', [])))} | "
                 f"{fm.get('stato', '?')} |")
    r += ["", "## Regole trasversali", "", "| Tema | Sinonimi | File | Fonti |", "|---|---|---|---|"]
    for f in sorted(REGOLE.glob("[!_]*.md")):
        fm = frontmatter(f.read_text()) or {}
        r.append(f"| {fm.get('tema', f.stem)} | {', '.join(fm.get('sinonimi', []))} | "
                 f"[regole/{f.name}](regole/{f.name}) | {', '.join(map(nome_fonte, fm.get('fonti', [])))} |")
    r += ["", "## Canali monitorati", "",
          "Non leggere i cataloghi: si interrogano con `strumenti/db.py trova`.", "",
          "| Canale | Video lunghi | Aggiornato | Note |", "|---|---|---|---|"]
    for f, cat in tutti_i_cataloghi():
        r.append(f"| [{cat['nome']}]({cat['url']}) | {len(cat['video'])} | {cat['aggiornato']} | {cat['note']} |")
    lac = leggi_lacune()
    r += ["", "## Argomenti mancanti", "",
          "Previsti: " + (" · ".join(lac["previsti"]) or "nessuno"),
          "", "Cercati senza fonte: " + (" · ".join(x[0] for x in lac["aperti"]) or "nessuno"), ""]
    return "\n".join(r)


def scrivi_indice():
    INDICE.write_text(genera_indice())


def cmd_indice(a):
    scrivi_indice()
    print(f"rigenerato {INDICE.relative_to(REPO)}")


# --- chiusura di uno studio ---------------------------------------------------------------------

def cmd_chiudi(a):
    f = fonte_id(a.fonte)
    nota = nota_di(f)
    if not nota.exists():
        raise Errore(f"manca la nota {nota.relative_to(REPO)}: `nota {f}`, poi completala")
    file_contr = re.findall(r"(?:schede|regole)/[\w-]+", a.contributo)
    for c in file_contr:
        if not (REPO / f"{c}.md").exists():
            raise Errore(f"{c}.md non esiste")
    voci = []  # un pezzo per file: "[nome](link) (dettagli)"
    for pezzo in re.split(r";\s*(?=(?:schede|regole)/)", a.contributo):
        m = re.match(r"\s*((?:schede|regole)/[\w-]+)[\s:,]*(.*)", pezzo)
        if not m:
            continue
        dett = m.group(2).strip(" ;:,")
        if dett.startswith("(") and dett.endswith(")"):
            dett = dett[1:-1].strip()
        voci.append(f"[{Path(m.group(1)).name}](../../{m.group(1)}.md)" + (f" ({dett})" if dett else ""))
    riga = "- **Contributi:** " + "; ".join(voci)
    testo = nota.read_text()
    if re.search(r"^- \*\*Contributi:\*\*.*$", testo, re.M):
        testo = re.sub(r"^- \*\*Contributi:\*\*.*$", riga, testo, count=1, flags=re.M)
    else:
        testo = re.sub(r"^(# .*\n\n(?:- .*\n)*)", lambda m: m.group(1) + riga + "\n", testo, count=1)
    nota.write_text(testo)
    reg = registra(f, a.stato, contributo=a.contributo, note=a.note)
    print(f"{f}: {stato_breve(reg, f)}")
    if a.lacuna:
        scheda = next((c for c in file_contr if c.startswith("schede/")), file_contr[0] if file_contr else "")
        colma_lacuna(a.lacuna, scheda + ".md")
    scrivi_indice()
    sys.exit(verifica())


# --- verifica -----------------------------------------------------------------------------------

LINK_YT = re.compile(r"\[(\d+:\d\d(?::\d\d)?)\]\(https://youtu\.be/([\w-]{11})\?t=(\d+)\)")


def fonti_citate(testo):
    ids = set(re.findall(r"youtu\.be/([\w-]{11})", testo)) | set(re.findall(r"youtube/([\w-]{11})\.md", testo))
    ids |= {f"web/{s}" for s in re.findall(r"fonti/web/([a-z0-9-]+)\.md", testo)}
    return ids


def verifica():
    reg, problemi = leggi_registro(), []
    p = problemi.append
    citati = {}
    for f in conoscenze():
        rel = f.relative_to(REPO).as_posix()
        testo = f.read_text()
        fm = frontmatter(testo)
        chiavi = ("argomento", "sinonimi", "fonti", "regole", "stato") if f.parent == SCHEDE else ("tema", "sinonimi", "fonti")
        if fm is None:
            p(f"{rel}: manca il frontmatter ({', '.join(chiavi)})")
            fm = {}
        for k in chiavi:
            if k not in fm:
                p(f"{rel}: frontmatter senza '{k}'")
        corpo = re.sub(r"^---\n.*?\n---\n", "", testo, flags=re.S)
        ids = fonti_citate(corpo)
        for x in set(fm.get("fonti", [])) ^ ids:
            p(f"{rel}: la fonte {x} è " + ("nel frontmatter ma non citata nel testo" if x in fm.get("fonti", [])
                                             else "citata nel testo ma assente dal frontmatter 'fonti'"))
        for x in ids:
            citati.setdefault(x, []).append(rel)
        in_codice = False
        for n, l in enumerate(corpo.splitlines(), 1):
            if l.startswith("```"):
                in_codice = not in_codice
            if in_codice or l.startswith("Fonte di ogni affermazione"):
                continue
            if re.search(r"<[a-z_ ]+>|&lt;", l):
                p(f"{rel}: segnaposto del modello rimasto: {l.strip()[:70]}")
            for m in LINK_YT.finditer(l):
                if int(secondi(m.group(1))) != int(m.group(3)):
                    p(f"{rel}: link {m.group(1)} punta a t={m.group(3)} (dovrebbe essere {int(secondi(m.group(1)))})")
            if re.search(r"\[[PVM]\]", l) and not (LINK_YT.search(l) or re.search(r"\]\([^)]*fonti/web/[a-z0-9-]+\.md", l)):
                p(f"{rel}: [P]/[V]/[M] senza link al minuto (o alla sezione della fonte web): {l.strip()[:70]}…")
            for dest in re.findall(r"\]\(((?!https?:|#)[^)\s]+)\)", l):
                if not (f.parent / dest.split("#")[0]).exists():
                    p(f"{rel}: link rotto {dest}")
        if f.parent == SCHEDE and len(testo.splitlines()) > 200:
            p(f"{rel}: oltre 200 righe, dividila (vedi studia-video.md, 'Schede grandi')")
    for x, dove in citati.items():
        r, nota = reg.get(x), nota_di(x)
        if not r:
            p(f"{x}: citato in {', '.join(dove)} ma assente dal registro")
        elif r["stato"] not in ("studiato", "parziale"):
            p(f"{x}: citato in {', '.join(dove)} ma nel registro è {r['stato']}")
        if not nota.exists():
            p(f"{x}: citato in {', '.join(dove)} ma senza nota {nota.relative_to(REPO)}")
            continue
        testo_nota = nota.read_text()
        for rel in dove:
            if f"{rel}" not in testo_nota:
                p(f"{nota.relative_to(REPO)}: non rimanda a {rel}, che la cita (`chiudi`)")
            if r and Path(rel).stem not in r["contributo"]:
                p(f"registro {x}: Contributo non nomina {rel}")
    for nota in list(NOTE_YT.glob("*.md")) + list(NOTE_WEB.glob("*.md")):
        x = nota.stem if nota.parent == NOTE_YT else f"web/{nota.stem}"
        if x not in reg:
            p(f"{nota.relative_to(REPO)}: nota senza riga nel registro")
        testo_nota = nota.read_text()
        for rel in re.findall(r"\]\(\.\./\.\./((?:schede|regole)/[\w-]+\.md)\)", testo_nota):
            if not (REPO / rel).exists():
                p(f"{nota.relative_to(REPO)}: rimanda a {rel}, che non esiste")
            elif x not in fonti_citate((REPO / rel).read_text()):
                p(f"{nota.relative_to(REPO)}: rimanda a {rel}, che però non la cita")
        if re.search(r"<[a-z_ \"]+>", testo_nota):
            p(f"{nota.relative_to(REPO)}: campi del modello ancora da completare (<…>)")
    for x, r in reg.items():
        if r["stato"] in ("studiato", "parziale"):
            if not nota_di(x).exists():
                p(f"registro {x}: {r['stato']} ma senza nota")
            if x not in citati:
                p(f"registro {x}: {r['stato']} ma nessuna scheda o regola lo cita")
    lac = leggi_lacune()
    for x in lac["colmati"]:
        m = re.search(r"\(\.\./(schede/[\w-]+\.md)\)", x[-1]) if len(x) == 3 else None
        if not m or not (REPO / m.group(1)).exists():
            p(f"fonti/lacune.md: lacuna colmata senza scheda esistente: {x[0] if x else '?'}")
    if not INDICE.exists() or INDICE.read_text() != genera_indice():
        p("INDICE.md non è aggiornato: lancia `indice`")
    print("\n".join(problemi) if problemi else
          f"tutto coerente: {len(conoscenze())} file di conoscenza, {len(reg)} fonti nel registro")
    return 1 if problemi else 0


def cmd_verifica(a):
    sys.exit(verifica())


# --- main ---------------------------------------------------------------------------------------

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    # id YouTube che iniziano con '-' (validi) non devono sembrare opzioni
    argv = [f"https://youtu.be/{x}" if re.fullmatch(r"-[\w-]{10}", x) and not x.startswith("--") else x for x in argv]
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)

    c = s.add_parser("trova"); c.add_argument("parole", nargs="+"); c.add_argument("--max", type=int, default=15)
    c.add_argument("--nuovi", action="store_true", help="nascondi studiati e scartati"); c.set_defaults(f=cmd_trova)
    c = s.add_parser("cerca"); c.add_argument("query"); c.add_argument("--n", type=int, default=10); c.set_defaults(f=cmd_cerca)
    c = s.add_parser("piano"); c.add_argument("--dettaglio", action="store_true"); c.set_defaults(f=cmd_piano)
    c = s.add_parser("prossimo"); c.add_argument("--n", type=int, default=1); c.add_argument("--argomento")
    c.set_defaults(f=cmd_prossimo)
    c = s.add_parser("stato"); c.add_argument("fonte", nargs="+"); c.set_defaults(f=cmd_stato)
    c = s.add_parser("info"); c.add_argument("video"); c.set_defaults(f=cmd_info)
    c = s.add_parser("trascrizione"); c.add_argument("video"); c.add_argument("--indice", action="store_true")
    c.add_argument("--da"); c.add_argument("--a"); c.add_argument("--rigenera", action="store_true")
    c.set_defaults(f=cmd_trascrizione)
    c = s.add_parser("archivia"); c.add_argument("video", nargs="*"); c.add_argument("--studiati", action="store_true")
    c.add_argument("--rigenera", action="store_true"); c.set_defaults(f=cmd_archivia)
    c = s.add_parser("cita"); c.add_argument("video"); c.add_argument("parole", nargs="+")
    c.add_argument("--max", type=int, default=5); c.set_defaults(f=cmd_cita)
    c = s.add_parser("controlla"); c.add_argument("file", nargs="+"); c.add_argument("--secondi", type=int, default=12)
    c.add_argument("--caratteri", type=int, default=160)
    c.add_argument("--fonte", help="solo le citazioni di questo video (quello appena studiato)")
    c.set_defaults(f=cmd_controlla)
    c = s.add_parser("provini"); c.add_argument("video"); c.add_argument("--ogni", type=int, default=5)
    c.add_argument("--da"); c.add_argument("--a"); c.add_argument("--scene", action="store_true"); c.set_defaults(f=cmd_provini)
    c = s.add_parser("fotogrammi"); c.add_argument("video"); c.add_argument("--at", required=True)
    c.add_argument("--res", type=int, default=480); c.add_argument("--crop"); c.set_defaults(f=cmd_fotogrammi)
    c = s.add_parser("nota"); c.add_argument("fonte"); c.add_argument("--url"); c.add_argument("--titolo")
    c.add_argument("--autore"); c.set_defaults(f=cmd_nota)
    c = s.add_parser("registra"); c.add_argument("fonte"); c.add_argument("--stato", required=True, choices=STATI)
    c.add_argument("--argomento"); c.add_argument("--contributo"); c.add_argument("--note")
    c.add_argument("--titolo"); c.add_argument("--canale", "--autore", dest="canale")
    c.add_argument("--forza", action="store_true", help="studiato/parziale anche senza nota"); c.set_defaults(f=cmd_registra)
    c = s.add_parser("chiudi"); c.add_argument("fonte"); c.add_argument("--contributo", required=True)
    c.add_argument("--stato", choices=("studiato", "parziale"), default="studiato"); c.add_argument("--note")
    c.add_argument("--lacuna", help="argomento da segnare come colmato"); c.set_defaults(f=cmd_chiudi)
    c = s.add_parser("lacuna"); c.add_argument("azione", choices=("prevista", "aggiungi", "colma")); c.add_argument("argomento")
    c.add_argument("--ricerche"); c.add_argument("--esito"); c.add_argument("--procedura"); c.add_argument("--scheda")
    c.set_defaults(f=cmd_lacuna)
    c = s.add_parser("indice"); c.set_defaults(f=cmd_indice)
    c = s.add_parser("verifica"); c.set_defaults(f=cmd_verifica)
    c = s.add_parser("catalogo"); c.add_argument("url"); c.add_argument("out"); c.add_argument("--nome", required=True)
    c.add_argument("--note"); c.set_defaults(f=cmd_catalogo)
    c = s.add_parser("aggiorna"); c.add_argument("--completo", action="store_true"); c.set_defaults(f=cmd_aggiorna)

    a = p.parse_args(argv)
    try:
        a.f(a)
    except Errore as e:
        sys.exit(f"errore: {e}")
    except FileNotFoundError as e:
        sys.exit(f"programma mancante: {e.filename} (servono yt-dlp, ffmpeg; vedi README)")
    except subprocess.CalledProcessError as e:
        err = (e.stderr or "").strip()
        consiglio = "\nYouTube limita le richieste (429): aspetta qualche minuto." if "429" in err else ""
        sys.exit(f"comando fallito: {' '.join(map(str, e.cmd[:3]))}…\n{err[-1500:]}{consiglio}")


if __name__ == "__main__":
    main()
