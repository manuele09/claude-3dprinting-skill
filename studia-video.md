# Studiare un video e ricavarne una scheda

Obiettivo: capire **la costruzione finale** del pezzo e **il motivo** di ogni feature, per poterla
rifare in CAD con misure nostre. Non serve trascrivere le quote del video.

Strumento: `strumenti/video.py` (yt-dlp + ffmpeg; output in `fonti/_media/<id>/`, escluso da git).
Lancia i comandi dalla radice del repository.

## 1. Metadati e trascrizione

```bash
python3 strumenti/video.py info <url>          # titolo, durata, capitoli -> info.md
python3 strumenti/video.py trascrizione <url>  # inglese originale, divisa per capitoli -> trascrizione.md
```

- La trascrizione chiede sempre l'**inglese originale** (`en-orig`): molti canali (Slant 3D
  compreso) hanno tracce doppiate in altre lingue che gli strumenti generici scelgono per sbaglio.
- Se yt-dlp riceve `429 Too Many Requests` (troppe richieste ravvicinate), lo script ripiega su
  youtube-transcript-api, che usa un'altra strada. Evita raffiche di richieste.
- Leggi la trascrizione per capitoli e individua **dove inizia la versione finale**. I canali che
  iterano (Slant 3D lo fa spesso) mostrano 3–8 versioni intermedie: annota solo i motivi che
  spiegano le feature finali.

## 2. Fogli provini

```bash
python3 strumenti/video.py provini <url> --ogni 5
```

Ogni foglio ha 36 fotogrammi con il minutaggio. Servono a vedere in un colpo d'occhio dove sono
le schermate CAD, i pezzi stampati in mano e le parti solo parlate. Per un video lungo usa
`--ogni 10`.

## 3. Fotogrammi dei punti chiave

```bash
python3 strumenti/video.py fotogrammi <url> --at 7:19,7:58,8:37            # 480p, dal video intero
python3 strumenti/video.py fotogrammi <url> --at 2:55 --res 1080           # scarica solo pochi secondi
python3 strumenti/video.py fotogrammi <url> --at 8:37 --crop 820:620:300:60
```

- Per capire la **forma** bastano 480–720p. Il 1080p serve solo per leggere un numero o un
  dettaglio piccolo a schermo.
- Guarda la versione finale da **più angolazioni**: il parlato è pieno di "like this", "right
  here", e solo le immagini dicono a cosa si riferisce.
- Se nel video non si vede la modellazione del pezzo finale, la ricetta CAD è una ricostruzione:
  marcala **[D]**.

## 4. Scrivere

1. La scheda per argomento in `schede/` (struttura in `schede/_modello.md`). Se l'argomento
   esiste già, **integra** la scheda invece di crearne un'altra.
   - Ogni riga che viene dal video porta [P] o [V] **e il minuto come link**
     (`[P] [6:10](https://youtu.be/<id>?t=370)`). Trova il minuto nella trascrizione: se la cosa
     non è detta né mostrata, è [D].
   - Aggiungi il video all'elenco **Fonti** della scheda.
2. La nota in `fonti/youtube/<id>.md`: titolo, canale, link, data di pubblicazione e di studio,
   tratto della versione finale, capitoli utili, e l'elenco delle **schede e regole** a cui ha
   contribuito (con link). Se lo studio è **parziale**, scrivi cosa resta da guardare e da quale
   minuto.
3. Una riga in `INDICE.md` per ogni scheda o regola nuova, con sinonimi utili alla ricerca.
4. Regole che valgono oltre il pezzo specifico: in `regole/`, richiamate dalla scheda.
5. Lo storico:
   ```bash
   python3 strumenti/video.py registra <id> --stato studiato --contributo "schede/<x>; regole/<y> R3–R5"
   python3 strumenti/video.py registra <id> --stato parziale --contributo "…" --note "manca il capitolo 4"
   python3 strumenti/video.py verifica
   ```
   `verifica` deve dire "tutto coerente". Se segnala un problema, correggilo prima di chiudere.
6. Se l'argomento era in `fonti/lacune.md`, sposta la riga tra le colmate.

Un video che a metà studio si rivela inutile (versione finale assente, solo pubblicità, già
coperto da un'altra fonte) va registrato `--stato scartato --note "<motivo>"`, e lo dici all'utente.

## 5. Verificare la ricetta

Prima di considerare la scheda pronta, costruisci il pezzo con text-to-cad e lancia il controllo di
stampabilità. Le correzioni che emergono (es. spigoli a lama) vanno nella ricetta, marcate **[E]**.

## Non fare

- Non mettere nel repository trascrizioni, fotogrammi o screenshot del video: restano in
  `fonti/_media/`.
- Non copiare le quote assolute del pezzo d'esempio.
- Non studiare un video senza che l'utente l'abbia scelto.
- Non ristudiare un video già **studiato**: controlla prima con `stato <id>`.
- Non scrivere `fonti/registro.md` a mano: usa `registra`.
