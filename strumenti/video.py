#!/usr/bin/env python3
"""Strumenti per studiare video YouTube di progettazione per la stampa 3D.

Richiede: yt-dlp (con un runtime JS, es. deno), ffmpeg. Fallback per le trascrizioni: uv
(usa `uvx --from youtube-transcript-api`).

Tutto ciò che scarica va in fonti/_media/<id>/, esclusa da git: trascrizioni e fotogrammi sono
contenuti di terzi e restano in locale.

Comandi:
  trova      <parole...>                   cerca nei cataloghi dei canali, con lo stato di ogni video
  cerca      "<query>" [--n 10]            ricerca su YouTube, con lo stato di ogni video
  stato      <url|id>...                   stato di un video nel registro (studiato, parziale, scartato)
  registra   <url|id> --stato S [--contributo …] [--note …]   aggiorna fonti/registro.md
  verifica                                 coerenza tra schede, regole, note delle fonti e registro
  aggiorna                                 rigenera tutti i cataloghi e mostra i video nuovi
  catalogo   <url-canale> <file.md>        elenco di video e playlist di un canale (Shorts esclusi)
  info       <url>                         titolo, durata, capitoli -> info.md
  trascrizione <url>                       trascrizione inglese originale, pulita, per capitoli
  provini    <url> [--ogni 5]              fogli provini (un fotogramma ogni N secondi)
  fotogrammi <url> --at 7:19,7:58 [--res 720] [--crop W:H:X:Y]
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MEDIA = REPO / "fonti" / "_media"
YTDLP = ["yt-dlp", "--no-update", "--sleep-requests", "1"]
CATALOGHI = REPO / "fonti" / "cataloghi"
REGISTRO = REPO / "fonti" / "registro.md"
NOTE = REPO / "fonti" / "youtube"
STATI = ("studiato", "parziale", "scartato")
SEGNO = {"studiato": "✔ studiato", "parziale": "◐ parziale", "scartato": "✗ scartato"}
RIGA_VIDEO = re.compile(r"^- \[(.*)\]\(https://youtu\.be/([\w-]{11})\) · (\S+)$")


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)


def video_id(url):
    if re.fullmatch(r"[\w-]{11}", url):
        return url
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", url)
    if not m:
        sys.exit(f"URL non riconosciuto: {url}")
    return m.group(1)


def cartella(url):
    d = MEDIA / video_id(url)
    d.mkdir(parents=True, exist_ok=True)
    return d


def hms(sec):
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"


def secondi(t):
    s = 0
    for p in t.split(":"):
        s = s * 60 + float(p)
    return s


# --- catalogo / cerca ---------------------------------------------------------------------------

def flat(url, campi="%(id)s\t%(duration_string)s\t%(title)s"):
    out = run(YTDLP + ["--flat-playlist", "--print", campi, url]).stdout
    return [l.split("\t") for l in out.splitlines() if l.strip()]


def cmd_catalogo(a):
    base = a.url.rstrip("/")
    video = flat(base + "/videos")
    try:  # gli Shorts non interessano: esclusi anche dalle playlist
        shorts = {v for v, *_ in flat(base + "/shorts")}
    except subprocess.CalledProcessError:  # canale senza scheda Shorts
        shorts = set()
    playlist = flat(base + "/playlists", "%(id)s\t%(playlist_count)s\t%(title)s")
    righe = [f"# Catalogo: {base}", "", f"{len(video)} video lunghi, {len(playlist)} playlist (Shorts esclusi).", ""]
    for pid, _, titolo in playlist:
        items = [i for i in flat(f"https://www.youtube.com/playlist?list={pid}") if i[0] not in shorts]
        if not items:
            continue
        righe += ["", f"## {titolo} ({len(items)})", f"https://www.youtube.com/playlist?list={pid}", ""]
        righe += [f"- [{t}](https://youtu.be/{v}) · {d}" for v, d, t in items]
    righe += ["", "## Tutti i video (dal più recente)", ""]
    righe += [f"- [{t}](https://youtu.be/{v}) · {d}" for v, d, t in video]
    Path(a.out).write_text("\n".join(righe) + "\n")
    print(f"scritto {a.out}: {len(video)} video, {len(playlist)} playlist")


def cmd_cerca(a):
    reg = leggi_registro()
    for v, d, ch, t, url in flat(f"ytsearch{a.n}:{a.query}",
                                 "%(id)s\t%(duration_string)s\t%(channel)s\t%(title)s\t%(url)s"):
        if "/shorts/" in url or (d[:1].isdigit() and secondi(d) <= 60):  # niente Shorts
            continue
        print(f"{d:>8}  {ch[:24]:<24}  {t}  https://youtu.be/{v}\n          {stato_breve(reg, v)}")


# --- registro dei video valutati ---------------------------------------------------------------

INTESTAZIONE = """# Registro dei video

Ogni video valutato ha una riga: **studiato** (conoscenza estratta, nota in `youtube/<id>.md`),
**parziale** (studiato solo in parte: la nota dice cosa manca), **scartato** (valutato e non utile:
il motivo evita di riproporlo). I video dei cataloghi che non compaiono qui non sono mai stati
valutati. Si aggiorna con `python3 strumenti/video.py registra`, non a mano.

| Video | Canale | Titolo | Stato | Data | Contributo | Note |
|---|---|---|---|---|---|---|
"""


def leggi_registro():
    reg = {}
    if REGISTRO.exists():
        for l in REGISTRO.read_text().splitlines():
            m = re.match(r"^\| \[([\w-]{11})\]", l)
            if m:
                c = [x.strip() for x in l.strip().strip("|").split("|")]
                reg[m.group(1)] = dict(zip(("video", "canale", "titolo", "stato", "data", "contributo", "note"), c))
    return reg


def scrivi_registro(reg):
    righe = []
    for v, r in sorted(reg.items(), key=lambda kv: (kv[1]["stato"], kv[1]["canale"], kv[1]["titolo"])):
        link = f"[{v}](youtube/{v}.md)" if (NOTE / f"{v}.md").exists() else f"[{v}](https://youtu.be/{v})"
        celle = [link] + [r[k].replace("|", "/") for k in ("canale", "titolo", "stato", "data", "contributo", "note")]
        righe.append("| " + " | ".join(celle) + " |")
    REGISTRO.write_text(INTESTAZIONE + "\n".join(righe) + "\n")


def indice_cataloghi():
    """id -> {titolo, durata, canale, playlist[]} da tutti i cataloghi."""
    idx = {}
    for f in sorted(CATALOGHI.glob("*.md")):
        testo = f.read_text().splitlines()
        canale = testo[0].rsplit("@", 1)[-1] if testo else f.stem
        sezione = ""
        for l in testo:
            if l.startswith("## "):
                sezione = re.sub(r" \(\d+\)$", "", l[3:])
            m = RIGA_VIDEO.match(l)
            if m:
                t, v, d = m.groups()
                e = idx.setdefault(v, {"titolo": t, "durata": d, "canale": canale, "playlist": []})
                if not sezione.startswith("Tutti i video") and sezione not in e["playlist"]:
                    e["playlist"].append(sezione)
    return idx


def stato_breve(reg, v):
    r = reg.get(v)
    if not r:
        return "· mai valutato"
    extra = r["contributo"] if r["stato"] != "scartato" else r["note"]
    return f"{SEGNO.get(r['stato'], r['stato'])} {r['data']}" + (f" ({extra})" if extra else "")


def cmd_trova(a):
    parole = [p.lower() for p in a.parole]
    reg, idx = leggi_registro(), indice_cataloghi()
    trovati = [(v, e) for v, e in idx.items() if all(p in e["titolo"].lower() for p in parole)]
    if not trovati:
        print("nessun video nei cataloghi: prova sinonimi in inglese, poi `cerca` su YouTube")
    for v, e in sorted(trovati, key=lambda ve: (ve[0] not in reg, ve[1]["canale"])):
        pl = f"  [{'; '.join(e['playlist'][:2])}]" if e["playlist"] else ""
        print(f"{e['durata']:>8}  {e['canale'][:18]:<18}  {e['titolo']}  https://youtu.be/{v}{pl}\n"
              f"          {stato_breve(reg, v)}")


def cmd_stato(a):
    reg, idx = leggi_registro(), indice_cataloghi()
    for u in a.video:
        v = video_id(u)
        e = idx.get(v, {})
        print(f"{v}  {e.get('titolo', '(non nei cataloghi)')}\n   {stato_breve(reg, v)}"
              + (f"\n   nota: fonti/youtube/{v}.md" if (NOTE / f"{v}.md").exists() else ""))


def cmd_registra(a):
    v = video_id(a.video)
    reg, idx = leggi_registro(), indice_cataloghi()
    r = reg.get(v)
    if not r:
        e = idx.get(v)
        if e:
            titolo, canale = e["titolo"], e["canale"]
        else:
            m = metadati(f"https://youtu.be/{v}")
            titolo, canale = m["title"], m["channel"]
        r = {"video": v, "canale": canale, "titolo": titolo, "contributo": "", "note": ""}
    from datetime import date
    r.update(stato=a.stato, data=date.today().isoformat())
    if a.contributo is not None:
        r["contributo"] = a.contributo
    if a.note is not None:
        r["note"] = a.note
    if a.stato != "scartato" and not (NOTE / f"{v}.md").exists():
        print(f"attenzione: manca la nota fonti/youtube/{v}.md (scrivila prima di registrare come {a.stato})")
    reg[v] = r
    scrivi_registro(reg)
    print(f"{v}: {stato_breve(reg, v)}")


def cmd_verifica(a):
    """Controlla che ogni conoscenza sia collegata a un video registrato e viceversa."""
    reg, problemi = leggi_registro(), []
    conoscenze = sorted((REPO / "schede").glob("[!_]*.md")) + sorted((REPO / "regole").glob("*.md"))
    indice = (REPO / "INDICE.md").read_text()
    citati = {}
    for f in conoscenze:
        rel = f.relative_to(REPO).as_posix()
        testo = f.read_text()
        if rel not in indice:
            problemi.append(f"{rel}: non compare in INDICE.md")
        ids = set(re.findall(r"youtube/([\w-]{11})\.md", testo)) | set(re.findall(r"youtu\.be/([\w-]{11})", testo))
        if not ids and "[E]" not in testo and "[D]" not in testo:
            problemi.append(f"{rel}: nessuna fonte citata")
        for v in ids:
            citati.setdefault(v, []).append(rel)
        if f.parent.name == "schede":
            senza = [l for l in testo.splitlines() if l.startswith("| ") and not l.startswith("|---")
                     and not re.search(r"\[[PVDE]\]", l) and "Feature" not in l]
            for l in senza:
                problemi.append(f"{rel}: riga di tabella senza marcatore di fonte: {l[:60]}…")
            for l in testo.splitlines():
                if l.startswith("| ") and re.search(r"\[[PV]\]", l) and not re.search(r"\d+:\d\d", l):
                    problemi.append(f"{rel}: [P]/[V] senza minuto del video: {l[:60]}…")
    for v, dove in citati.items():
        r = reg.get(v)
        if not r:
            problemi.append(f"{v}: citato in {', '.join(dove)} ma assente dal registro")
        elif r["stato"] == "scartato":
            problemi.append(f"{v}: citato in {', '.join(dove)} ma registrato come scartato")
        if not (NOTE / f"{v}.md").exists():
            problemi.append(f"{v}: citato in {', '.join(dove)} ma senza nota fonti/youtube/{v}.md")
        else:
            nota = (NOTE / f"{v}.md").read_text()
            for rel in dove:
                if Path(rel).stem not in nota:
                    problemi.append(f"fonti/youtube/{v}.md: non rimanda a {rel}, che lo cita")
    for v, r in reg.items():
        if r["stato"] != "scartato":
            if not (NOTE / f"{v}.md").exists():
                problemi.append(f"{v}: {r['stato']} nel registro ma senza nota")
            if v not in citati:
                problemi.append(f"{v}: {r['stato']} nel registro ma nessuna scheda o regola lo cita")
    for f in NOTE.glob("*.md"):
        if f.stem not in reg:
            problemi.append(f"fonti/youtube/{f.name}: nota senza riga nel registro")
    print("\n".join(problemi) if problemi else
          f"tutto coerente: {len(conoscenze)} file di conoscenza, {len(reg)} video nel registro")
    sys.exit(1 if problemi else 0)


def cmd_aggiorna(a):
    prima = set(indice_cataloghi())
    for f in sorted(CATALOGHI.glob("*.md")):
        url = f.read_text().splitlines()[0].removeprefix("# Catalogo: ").strip()
        cmd_catalogo(argparse.Namespace(url=url, out=str(f)))
    reg, dopo = leggi_registro(), indice_cataloghi()
    nuovi = [(v, e) for v, e in dopo.items() if v not in prima]
    print(f"\n{len(nuovi)} video nuovi dall'ultimo aggiornamento:" if nuovi else "\nnessun video nuovo")
    for v, e in nuovi:
        print(f"{e['durata']:>8}  {e['canale'][:18]:<18}  {e['titolo']}  https://youtu.be/{v}")


# --- info ---------------------------------------------------------------------------------------

def metadati(url):
    d = cartella(url)
    f = d / "info.json"
    if not f.exists():
        out = run(YTDLP + ["-J", "--skip-download", url]).stdout
        j = json.loads(out)
        keep = {k: j.get(k) for k in ("id", "title", "channel", "duration", "upload_date", "chapters", "webpage_url")}
        f.write_text(json.dumps(keep, indent=1, ensure_ascii=False))
    return json.loads(f.read_text())


def cmd_info(a):
    m = metadati(a.url)
    righe = [f"# {m['title']}", "", f"- Canale: {m['channel']}", f"- Durata: {hms(m['duration'])}",
             f"- Pubblicato: {m['upload_date']}", f"- Link: {m['webpage_url']}", "", "## Capitoli", ""]
    for c in m.get("chapters") or []:
        righe.append(f"- {hms(c['start_time'])} {c['title']}")
    out = cartella(a.url) / "info.md"
    out.write_text("\n".join(righe) + "\n")
    print(out.read_text())


# --- trascrizione -------------------------------------------------------------------------------

def da_vtt(testo):
    """Cue (inizio, testo) da un VTT, togliendo tag e righe ripetute dei sottotitoli automatici."""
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


def scarica_sottotitoli(url, d):
    for lingua in ("en-orig", "en"):
        for f in d.glob("sub.*.vtt"):
            f.unlink()
        try:
            run(YTDLP + ["--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs", lingua,
                         "--sub-format", "vtt", "-o", str(d / "sub"), url])
        except subprocess.CalledProcessError:
            continue
        vtt = sorted(d.glob("sub.*.vtt"))
        if vtt:
            return da_vtt(vtt[0].read_text()), f"yt-dlp ({lingua})"
    # Fallback: youtube-transcript-api, altra strada verso YouTube (utile se yt-dlp riceve 429).
    if shutil.which("uvx"):
        out = run(["uvx", "--from", "youtube-transcript-api", "youtube_transcript_api",
                   video_id(url), "--languages", "en", "--format", "json"]).stdout
        dati = json.loads(out)[0]
        return [(int(x["start"]), x["text"].replace("\n", " ")) for x in dati], "youtube-transcript-api (en)"
    sys.exit("nessuna trascrizione inglese disponibile")


def cmd_trascrizione(a):
    m = metadati(a.url)
    d = cartella(a.url)
    cue, fonte = scarica_sottotitoli(a.url, d)
    capitoli = m.get("chapters") or [{"start_time": 0, "title": m["title"]}]
    righe = [f"# Trascrizione: {m['title']}", "", f"Fonte: {fonte}. Contenuto di terzi: solo uso locale.", ""]
    i = 0
    for k, c in enumerate(capitoli):
        fine = capitoli[k + 1]["start_time"] if k + 1 < len(capitoli) else 10 ** 9
        testo = []
        while i < len(cue) and cue[i][0] < fine:
            testo.append(cue[i][1])
            i += 1
        righe += [f"## [{hms(c['start_time'])}] {c['title']}", "", " ".join(testo), ""]
    out = d / "trascrizione.md"
    out.write_text("\n".join(righe))
    print(f"scritto {out} ({len(cue)} righe, {fonte})")


# --- provini e fotogrammi -----------------------------------------------------------------------

def video_locale(url, d, altezza=480):
    f = d / f"video_{altezza}p.mp4"
    if not f.exists():
        run(YTDLP + ["-f", f"bv*[height<={altezza}][ext=mp4]+ba[ext=m4a]/b[height<={altezza}]",
                     "--merge-output-format", "mp4", "-o", str(f), url])
    return f


def cmd_provini(a):
    d = cartella(a.url)
    v = video_locale(a.url, d)
    out = d / "provini"
    out.mkdir(exist_ok=True)
    for f in out.glob("*.jpg"):
        f.unlink()
    filtro = (f"fps=1/{a.ogni},scale=320:-1,"
              "drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,"
              "tile=6x6")
    run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(v), "-vf", filtro, str(out / "foglio_%02d.jpg")])
    for f in sorted(out.glob("*.jpg")):
        print(f)
    print(f"un fotogramma ogni {a.ogni} s, 36 per foglio: il foglio n parte da {36 * a.ogni} s x (n-1)")


def cmd_fotogrammi(a):
    d = cartella(a.url)
    out = d / "fotogrammi"
    out.mkdir(exist_ok=True)
    istanti = [t.strip() for t in a.at.split(",") if t.strip()]
    if a.res > 480:
        # Scarica solo pochi secondi attorno a ogni istante, alla risoluzione richiesta.
        for t in istanti:
            s = secondi(t)
            inizio = max(0.0, s - 4)
            clip = d / f"clip_{a.res}p_{int(s)}.mp4"
            if not clip.exists() or clip.stat().st_size < 10_000:
                run(YTDLP + ["-f", f"bv*[height<={a.res}][ext=mp4][protocol=https]/bv*[height<={a.res}][protocol=https]",
                             "--download-sections", f"*{inizio}-{s + 4}", "-o", str(clip), a.url])
            # Il clip parte circa da `inizio` (al keyframe più vicino): errore di qualche decimo di secondo.
            sorgente, ss = clip, s - inizio
            estrai(sorgente, ss, out / f"t{t.replace(':', 'm')}_{a.res}p.png", a.crop)
    else:
        v = video_locale(a.url, d)
        for t in istanti:
            estrai(v, secondi(t), out / f"t{t.replace(':', 'm')}_480p.png", a.crop)


def estrai(sorgente, ss, dest, crop):
    vf = ["-vf", f"crop={crop}"] if crop else []
    run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", str(sorgente), "-frames:v", "1", *vf, str(dest)])
    print(dest)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("catalogo"); c.add_argument("url"); c.add_argument("out"); c.set_defaults(f=cmd_catalogo)
    c = s.add_parser("trova"); c.add_argument("parole", nargs="+"); c.set_defaults(f=cmd_trova)
    c = s.add_parser("stato"); c.add_argument("video", nargs="+"); c.set_defaults(f=cmd_stato)
    c = s.add_parser("registra"); c.add_argument("video"); c.add_argument("--stato", required=True, choices=STATI)
    c.add_argument("--contributo"); c.add_argument("--note"); c.set_defaults(f=cmd_registra)
    c = s.add_parser("verifica"); c.set_defaults(f=cmd_verifica)
    c = s.add_parser("aggiorna"); c.set_defaults(f=cmd_aggiorna)
    c = s.add_parser("cerca"); c.add_argument("query"); c.add_argument("--n", type=int, default=10); c.set_defaults(f=cmd_cerca)
    for nome, f in (("info", cmd_info), ("trascrizione", cmd_trascrizione)):
        c = s.add_parser(nome); c.add_argument("url"); c.set_defaults(f=f)
    c = s.add_parser("provini"); c.add_argument("url"); c.add_argument("--ogni", type=int, default=5); c.set_defaults(f=cmd_provini)
    c = s.add_parser("fotogrammi"); c.add_argument("url"); c.add_argument("--at", required=True)
    c.add_argument("--res", type=int, default=480); c.add_argument("--crop"); c.set_defaults(f=cmd_fotogrammi)
    a = p.parse_args()
    try:
        a.f(a)
    except subprocess.CalledProcessError as e:
        sys.exit(f"comando fallito: {' '.join(e.cmd[:3])}…\n{(e.stderr or '')[-1500:]}")


if __name__ == "__main__":
    main()
