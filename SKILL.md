---
name: 3dprinting
description: Database di conoscenze per progettare pezzi da stampa 3D FDM, con schede per argomento (ganci, cerniere, incastri a scatto, molle, fori, tolleranze…) ricavate da video e guide. Usala quando l'utente chiede di progettare, migliorare o irrobustire un pezzo da stampare, o chiede come si progetta una certa feature per la stampa 3D; anche per studiare un video YouTube di progettazione e ricavarne una scheda. Si appoggia al plugin text-to-cad per modellare (build123d), controllare la stampabilità e la resistenza. Non serve per slicing o invio alla stampante in sé (skill text-to-cad:print3d).
---

# Progettare per la stampa 3D: database di conoscenze

Il database sta accanto a questo file. **Non leggerlo tutto**: apri solo ciò che serve alla richiesta.

| File | Contenuto | Quando aprirlo |
|---|---|---|
| `INDICE.md` | Una riga per scheda e per regola: argomento, sinonimi, file; canali; argomenti da coprire | Sempre, per primo |
| `schede/<argomento>.md` | Costruzione finale, feature e motivi, ricetta parametrica, fonti | Solo le schede pertinenti |
| `regole/<tema>.md` | Regole trasversali (orientamento, fori, pareti…) | Quando una scheda le richiama o la richiesta le tocca |
| `fonti/registro.md` | **Storico dei video valutati**: studiato, parziale o scartato, con data e a cosa ha contribuito | Lo interroghi con `video.py stato`/`trova`; lo scrivi con `video.py registra` |
| `fonti/youtube/<id>.md` | Cosa contiene un video studiato, dove è la versione finale, verso quali schede punta | Per verificare una fonte o riprendere uno studio parziale |
| `fonti/lacune.md` | Argomenti cercati senza trovare una fonte, con le ricerche già fatte | Prima di cercare una fonte per un argomento mancante |
| `fonti/cataloghi/<canale>.md` | Tutti i video lunghi di un canale monitorato (Shorts esclusi) | Mai a mano: si interrogano con `video.py trova` |
| `studia-video.md` | Procedura per estrarre una scheda da un video | Quando serve studiare un video |
| `schede/_modello.md` | Struttura di una scheda | Quando ne scrivi una |

Comandi (dalla radice del repository, `python3 strumenti/video.py <comando>`):

| Comando | A cosa serve |
|---|---|
| `trova <parole inglesi>` | Cerca nei cataloghi dei canali monitorati e dice per ogni video se è già studiato, parziale, scartato o mai valutato |
| `cerca "<query>"` | Cerca su tutto YouTube (Shorts esclusi), con lo stesso stato |
| `stato <id>` | Stato di un video nel registro |
| `registra <id> --stato studiato\|parziale\|scartato --contributo "…" --note "…"` | Aggiorna lo storico |
| `verifica` | Controlla che ogni conoscenza sia collegata a un video registrato e viceversa |
| `aggiorna` | Rigenera i cataloghi e mostra i video nuovi dei canali monitorati |

## Procedura

1. **Cerca nell'indice.** Leggi `INDICE.md` e individua le schede pertinenti, anche per sinonimi
   (es. "clip", "snap-fit" → incastri a scatto). Apri solo quelle e le regole che richiamano.
2. **Valuta la copertura** della richiesta e dillo all'utente in una riga:
   - **coperta**: la scheda risponde alla richiesta → vai al passo 5;
   - **parziale**: la scheda c'è ma non copre l'aspetto chiesto (una variante, un carico, un
     materiale diverso) → cerca una fonte solo per quell'aspetto (passo 3), poi integra la scheda;
   - **mancante**: nessuna scheda → passo 3.
3. **Cerca una fonte**, in quest'ordine, senza scaricare nulla:
   1. leggi `fonti/lacune.md`: se l'argomento è già stato cercato, non ripetere le stesse ricerche;
   2. `trova` con 2–3 formulazioni in inglese e sinonimi (es. `trova snap fit`, `trova clip`,
      `trova cantilever`). Prima i canali monitorati: sono fonti già selezionate;
   3. se i cataloghi non bastano, `cerca "<query>" --n 10` su tutto YouTube;
   4. usa lo stato accanto a ogni video: un **studiato** si riusa leggendo la sua nota e le sue
      schede, senza ristudiarlo; un **parziale** si riprende da dove la nota dice; uno
      **scartato** non si ripropone, salvo che il motivo dello scarto non valga per questa richiesta.
   Proponi all'utente 2–3 video mai valutati (titolo, canale, durata, perché è promettente) e
   **aspetta la sua scelta**: ogni studio scarica media e richiede tempo.
   - I video che valuti dal titolo o dall'anteprima e scarti, e quelli che l'utente rifiuta
     come non pertinenti, li registri `--stato scartato --note "<motivo>"`.
   - Se non trovi nulla di adatto, o l'utente sceglie di non studiare un video: aggiungi una riga
     in `fonti/lacune.md` (argomento, data, ricerche fatte, esito), poi procedi con le regole
     trasversali e la tua conoscenza generale, marcando tutto **[D]** e dicendolo all'utente.
4. **Studia il video scelto** seguendo `studia-video.md`. Alla fine, senza chiedere conferma:
   scheda (nuova o integrata), nota in `fonti/youtube/<id>.md`, riga in `INDICE.md`,
   `registra` nel registro, lacuna spostata tra le colmate se c'era. Poi lancia `verifica`.
5. **Modella con text-to-cad** (skill `text-to-cad:cad`): build123d, pezzo già orientato come si
   stampa, parametri in testa allo script. Poi controlla la stampabilità
   (`cad model dfm <id> --process printing --technology fdm --material <m> --layer-height <h> --nozzle <w>`)
   e, se il pezzo porta carico, la resistenza (`text-to-cad:fea`). La verifica FEA tratta il
   materiale come isotropo: serve a confrontare varianti, non a garantire la tenuta tra gli strati.
   Le misure assolute non vengono dalla scheda: si ricavano dai requisiti dell'utente (vite,
   carico, ingombri) e dai parametri del processo (`h` altezza strato, `w` larghezza linea,
   `n` perimetri; predefiniti 0.2 / 0.4 / 3 se l'utente non dice altro).
6. **Chiudi il ciclo.** Se il progetto o la stampa rivelano qualcosa che la scheda non diceva
   (uno spigolo a lama, una proporzione sbagliata, una tolleranza), aggiorna la scheda nella
   sezione "Esperienza" con data e motivo, marcata **[E]**.

Quando l'utente chiede di aggiornare i canali o se ci sono video nuovi: `aggiorna`, poi segnala
solo i nuovi video pertinenti alla progettazione. Per aggiungere un canale:
`catalogo <url-canale> fonti/cataloghi/<nome>.md` e una riga in `INDICE.md`.

## Regole di contenuto

- Dai video si prende **solo la costruzione finale**: gli step intermedi servono solo a spiegare
  il motivo di una feature.
- Niente quote assolute dei pezzi d'esempio: solo proporzioni indicative e parametri relativi al
  processo.
- **Ogni conoscenza è collegata al video da cui viene.** Ogni affermazione porta la sua fonte:
  **[P]** detto nel video, **[V]** visto nei fotogrammi, **[D]** dedotto da Claude, **[E]**
  verificato in un nostro progetto o stampa. Accanto a [P] e [V] va il minuto, come link
  (`[6:10](https://youtu.be/<id>?t=370)`); se la scheda ha più fonti, il link stesso dice quale.
  Il collegamento vale nei due sensi: la nota `fonti/youtube/<id>.md` elenca le schede e regole
  a cui il video ha contribuito, e il registro lo riassume. `verifica` controlla tutto questo.
- Non marcare [P] ciò che il video non dice: se non trovi il passaggio nella trascrizione, è [D].
- Gli Shorts non si usano come fonte.
- Il repository è **pubblico**: trascrizioni complete e fotogrammi dei video restano in
  `fonti/_media/`, esclusa da git. Nelle schede vanno link e minutaggi, non immagini di terzi.
  Le immagini nostre (render, FEA) vanno in `schede/img/`.
