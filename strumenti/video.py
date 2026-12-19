#!/usr/bin/env python3
"""Strumenti per studiare video YouTube di progettazione per la stampa 3D.

Richiede: yt-dlp (con un runtime JS, es. deno), ffmpeg. Fallback per le trascrizioni: uv
(usa `uvx --from youtube-transcript-api`).

Tutto ciò che scarica va in fonti/_media/<id>/, esclusa da git: trascrizioni e fotogrammi sono
contenuti di terzi e restano in locale.

Comandi:
  catalogo   <url-canale> <file.md>        elenco di video e playlist di un canale
  cerca      "<query>" [--n 10]            ricerca su YouTube (titolo, durata, canale, link)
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


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)


def video_id(url):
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
    playlist = flat(base + "/playlists", "%(id)s\t%(playlist_count)s\t%(title)s")
    righe = [f"# Catalogo: {base}", "", f"{len(video)} video lunghi, {len(playlist)} playlist.", ""]
    for pid, _, titolo in playlist:
        items = flat(f"https://www.youtube.com/playlist?list={pid}")
        righe += ["", f"## {titolo} ({len(items)})", f"https://www.youtube.com/playlist?list={pid}", ""]
        righe += [f"- [{t}](https://youtu.be/{v}) · {d}" for v, d, t in items]
    righe += ["", "## Tutti i video (dal più recente)", ""]
    righe += [f"- [{t}](https://youtu.be/{v}) · {d}" for v, d, t in video]
    Path(a.out).write_text("\n".join(righe) + "\n")
    print(f"scritto {a.out}: {len(video)} video, {len(playlist)} playlist")


def cmd_cerca(a):
    for v, d, ch, t in flat(f"ytsearch{a.n}:{a.query}", "%(id)s\t%(duration_string)s\t%(channel)s\t%(title)s"):
        print(f"{d:>8}  {ch[:24]:<24}  {t}  https://youtu.be/{v}")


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
