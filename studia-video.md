# Studiare una fonte e ricavarne una scheda

Obiettivo: capire **la costruzione finale** del pezzo e **il motivo** di ogni feature, per poterla
rifare in CAD con misure nostre. Lancia i comandi dalla radice del repository; `db` sta per
`python3 strumenti/db.py`. I media scaricati vanno in `fonti/_media/<id>/`, esclusa da git.

Prima di tutto: `db stato <id>`. Un video **studiato** non si ristudia; un **parziale** si
riprende da dove dice la sua nota.

Poi **`db archivia <url>`**: una sola sessione di download salva in `fonti/_media/<id>/` il video
a 1080p con audio, tutti i sottotitoli inglesi, i metadati completi (descrizione, capitoli, tag) e
la miniatura. Da lì in poi trascrizione, provini, fotogrammi e citazioni lavorano in locale, senza
altre richieste a YouTube, anche per rianalizzare il video in futuro. Non cancellare l'archivio.

## 1. Orientarsi senza leggere tutto

```bash
db info <url>                      # titolo, durata, capitoli
db trascrizione <url> --indice     # scarica la trascrizione; stampa i capitoli con il numero di parole
db trascrizione <url> --da 7:19 --a 8:49   # leggi solo i tratti che servono
```

- La trascrizione è l'**inglese originale** (`en-orig`): molti canali hanno tracce doppiate che
  gli strumenti generici scelgono per sbaglio. Ogni ~30 s c'è un segno `[m:ss]`.
- Dai titoli dei capitoli individua **dove inizia la versione finale** e leggi quel tratto. Dei
  tratti intermedi leggi solo ciò che spiega una feature finale. Leggi il file intero solo se
  il video non ha capitoli e dura meno di 15 minuti.
- I canali che iterano (Slant 3D lo fa spesso) mostrano 3–8 versioni intermedie: si annotano solo
  i motivi che spiegano le feature finali.

## 2. Immagini

```bash
db provini <url> --da 7:19 --a 8:49        # 36 fotogrammi per foglio, uno ogni 5 s, solo quel tratto
db provini <url> --scene                   # un fotogramma per cambio di scena: meno fogli
db fotogrammi <url> --at 7:19,7:58,8:37    # 480p, scarica solo pochi secondi attorno a ogni istante
db fotogrammi <url> --at 2:55 --res 1080   # per leggere un numero o un dettaglio piccolo
db fotogrammi <url> --at 8:37 --crop 820:620:300:60
```

- Per i video lunghi usa sempre `--da/--a` o `--scene`: senza, `provini` scarica il video intero.
- Guarda la versione finale da **più angolazioni**: il parlato è pieno di "like this", "right
  here", e solo le immagini dicono a cosa si riferisce.

## 3. Collegare ogni affermazione alla fonte

```bash
db cita <url> chamfer edges        # dove il video dice queste parole, con il link al minuto pronto
db controlla schede/<x>.md         # ogni [P]/[V] della scheda accanto al testo detto in quel punto
```

Marcatori:

| | Significato | Serve il link al minuto |
|---|---|---|
| **[P]** | detto nella fonte | sì |
| **[V]** | visto nei fotogrammi | sì |
| **[M]** | dato misurato in una prova della fonte (es. CNC Kitchen): scrivi anche materiale, stampante e parametri della prova | sì |
| **[D]** | dedotto da Claude | no |
| **[C]** | verificato da noi in CAD: DFM, FEA | no, ma data e link allo script |
| **[E]** | verificato da noi stampando | no, ma data |

- Se `cita` non trova la frase, la cosa **non è detta**: è [V] se si vede, altrimenti [D].
- Se la modellazione del pezzo finale non si vede, la ricetta è una ricostruzione: scrivilo in
  testa alla ricetta, **[D]**.
- Prima di chiudere lancia `controlla` sulla scheda e rileggi le coppie: è il modo economico di
  accorgersi di un [P] che il video non dice.

## 4. Cosa si scrive e cosa no

- **Solo la costruzione finale.** Gli step intermedi servono solo a spiegare una feature.
- **Niente quote del pezzo d'esempio:** si scrivono proporzioni e parametri relativi al processo
  (`h`, `w`, `n`). Sono ammessi i **dati misurati** [M] (resistenze, giochi, diametri per inserti),
  con le condizioni della prova: vanno di preferenza in `regole/`.
- **Materiale di terzi:** trascrizioni, fotogrammi e screenshot restano in `fonti/_media/`. Nel
  repository (pubblico) vanno link e minuti; le immagini nostre (render, FEA) in `schede/img/`.
- **Fonti in conflitto:** non cancellare la versione vecchia. Scrivi la divergenza nella sezione
  "Divergenze tra fonti" e segui, in quest'ordine: [E] e [M] (prove reali), poi [P]/[V] della
  fonte più specifica per il caso, poi [D]. A parità, la più recente.
- **Unire più fonti sullo stesso argomento:** una scheda per argomento, mai una per video. Se la
  scheda esiste, integrala: aggiungi la fonte al frontmatter e all'elenco Fonti, aggiungi solo ciò
  che è nuovo (una feature, un'impostazione, una variante, un dato misurato), e sulle cose già
  presenti aggiungi il nuovo link accanto a quello vecchio invece di riscriverle. Se la nuova
  fonte non aggiunge nulla, chiudila comunque come studiata con `--note "conferma, nulla di nuovo"`:
  il suo link accanto alle affermazioni che conferma rende la scheda più solida. Le regole valide
  per più argomenti vanno in `regole/`, non ripetute in ogni scheda.
- **Video che toccano più argomenti:** studia a fondo solo l'argomento del piano, ma nella nota
  del video aggiungi una sezione `## Altri argomenti` con una riga per ciascuno:
  `- <chiave-argomento>: [m:ss](link)–m:ss, <cosa dice in una riga>` (chiavi come in `db piano`).
  Quando poi si studia quell'argomento, si parte da qui: `grep -l "<chiave>" fonti/youtube/*.md`
  trova i tratti già individuati, che si leggono dall'archivio senza richieste. Integrati quei tratti,
  rilancia `db chiudi <id vecchio> --contributo "<contributi di prima>; <file nuovo>"`.
- **Pezzi o impostazioni:** per pezzi e feature usa `schede/_modello.md`; per slicer,
  calibrazione, qualità, difetti, materiali e finitura usa `schede/_modello-impostazioni.md`.
  `db prossimo` indica quale.
- **Schede grandi:** oltre 200 righe (`verifica` lo segnala) dividi in `schede/<argomento>.md`
  (costruzione principale) e `schede/<argomento>-<variante>.md`, collegate tra loro.

## 5. Scrivere e chiudere

1. `db nota <id>`: crea lo scheletro della nota con titolo, canale, date e capitoli già
   linkati. Completa i campi tra `<>`; se lo studio è **parziale**, scrivi cosa manca e da quale minuto.
2. La scheda in `schede/` secondo `schede/_modello.md`: se l'argomento esiste, **integra** quella.
   Le regole valide oltre il pezzo vanno in `regole/` (con lo stesso frontmatter: tema, sinonimi, fonti).
3. Chiudi con un solo comando:
   ```bash
   db chiudi <id> --contributo "schede/<x>; regole/<y> O3–O5" [--lacuna "<argomento>"] [--stato parziale --note "manca …"]
   ```
   Registra la fonte, scrive i contributi nella nota, segna la lacuna come colmata, rigenera
   `INDICE.md` e lancia `verifica`. Se `verifica` segnala problemi, correggili e rilancia `db verifica`.
4. Commit locale (`git add` dei file scritti, messaggio "Scheda <argomento> da <canale>"). Il push
   solo se l'utente lo chiede.

## Casi particolari

- **Video senza sottotitoli inglesi:** `trascrizione` lo dice e non scrive nulla. Studia dalle
  immagini (tutto [V]) e chiudi con `--stato parziale --note "solo immagini, senza trascrizione"`.
  Trascrivere l'audio in locale (Whisper) richiede un'installazione: solo con il consenso dell'utente.
- **429 Too Many Requests:** YouTube limita le richieste ravvicinate. Lo script prova un'altra
  strada per la trascrizione; per il resto aspetta qualche minuto. Evita raffiche di comandi.
- **Video che si rivela inutile a metà** (versione finale assente, solo pubblicità, già coperto):
  `db registra <id> --stato scartato --argomento "<argomento>" --note "<motivo>"` e dillo all'utente.
- **Fonte non YouTube** (guida, PDF, articolo): `db nota web/<slug> --url <url> --titolo "…" --autore "…"`,
  poi `db registra web/<slug> --stato candidato --titolo "…" --autore "…"` se non è ancora nel registro.
  Nelle schede si cita con un link alla nota e la sezione o pagina come testo:
  `[P] [§ Tolerances](../fonti/web/<slug>.md)`. Il resto è uguale.

## Non fare

- Non studiare una fonte che l'utente non ha scelto, salvo lo studio autonomo del piano (vedi SKILL.md).
- Non scrivere a mano `fonti/registro.md`, `fonti/lacune.md` né `INDICE.md`: usa i comandi.
- Non mettere nel repository trascrizioni, fotogrammi o screenshot di terzi.
