---
name: 3dprinting
description: Database di conoscenze per progettare pezzi da stampa 3D FDM, con schede per argomento (ganci, cerniere, incastri a scatto, molle, fori, tolleranze…) ricavate da video e guide. Usala quando l'utente chiede di progettare, migliorare o irrobustire un pezzo da stampare, o chiede come si progetta una certa feature per la stampa 3D; anche per studiare un video YouTube di progettazione e ricavarne una scheda. Si appoggia al plugin text-to-cad per modellare (build123d), controllare la stampabilità e la resistenza. Non serve per slicing o invio alla stampante in sé (skill text-to-cad:print3d).
---

# Progettare per la stampa 3D: database di conoscenze

Il database sta accanto a questo file. **Non leggerlo tutto**: apri solo ciò che serve alla richiesta.

| File | Contenuto | Quando aprirlo |
|---|---|---|
| `INDICE.md` | Una riga per scheda e per regola: argomento, sinonimi, file | Sempre, per primo |
| `schede/<argomento>.md` | Costruzione finale, feature e motivi, ricetta parametrica, fonti | Solo le schede pertinenti |
| `regole/<tema>.md` | Regole trasversali (orientamento, fori, pareti…) | Quando una scheda le richiama o la richiesta le tocca |
| `fonti/youtube/<id>.md` | Cosa contiene un video e verso quali schede punta | Per verificare una fonte |
| `fonti/cataloghi/<canale>.md` | Elenco di tutti i video di un canale | Solo con `grep`, mai per intero (sono grandi) |
| `studia-video.md` | Procedura per estrarre una scheda da un video | Quando manca una scheda e serve una fonte |
| `schede/_modello.md` | Struttura di una scheda | Quando ne scrivi una |

## Procedura

1. **Cerca nell'indice.** Leggi `INDICE.md` e individua le schede pertinenti, anche per sinonimi
   (es. "clip", "snap-fit" → incastri a scatto). Apri solo quelle e le regole che richiamano.
2. **Se la scheda c'è**, usala come base del progetto: ricetta parametrica, feature con il loro
   motivo, verifiche. Le misure assolute non vengono dalla scheda: si ricavano dai requisiti
   dell'utente (vite, carico, ingombri) e dai parametri del processo (`h` altezza strato,
   `w` larghezza linea, `n` perimetri; predefiniti 0.2 / 0.4 / 3 se l'utente non dice altro).
3. **Se la scheda manca**, cerca una fonte:
   - prima nei cataloghi dei canali noti: `grep -i "<parola chiave>" fonti/cataloghi/*.md`;
   - poi su YouTube: `python3 strumenti/video.py cerca "<query in inglese>" --n 10`.
   Proponi all'utente 2–3 video (titolo, canale, durata, perché) e **aspetta la sua scelta**
   prima di studiarli: ogni studio scarica media e richiede tempo.
4. **Studia il video scelto** seguendo `studia-video.md`, scrivi la scheda secondo
   `schede/_modello.md`, registra la fonte in `fonti/youtube/` e aggiorna `INDICE.md`.
   Questi file li scrivi senza chiedere conferma.
5. **Modella con text-to-cad** (skill `text-to-cad:cad`): build123d, pezzo già orientato come si
   stampa, parametri in testa allo script. Poi controlla la stampabilità
   (`cad model dfm <id> --process printing --technology fdm --material <m> --layer-height <h> --nozzle <w>`)
   e, se il pezzo porta carico, la resistenza (`text-to-cad:fea`). La verifica FEA tratta il
   materiale come isotropo: serve a confrontare varianti, non a garantire la tenuta tra gli strati.
6. **Chiudi il ciclo.** Se il progetto o la stampa rivelano qualcosa che la scheda non diceva
   (uno spigolo a lama, una proporzione sbagliata, una tolleranza), aggiorna la scheda nella
   sezione "Esperienza" con data e motivo.

## Regole di contenuto

- Dai video si prende **solo la costruzione finale**: gli step intermedi servono solo a spiegare
  il motivo di una feature.
- Niente quote assolute dei pezzi d'esempio: solo proporzioni indicative e parametri relativi al
  processo.
- Ogni affermazione porta la sua fonte: **[P]** detto nel video, **[V]** visto nei fotogrammi,
  **[D]** dedotto da Claude, **[E]** verificato in un nostro progetto o stampa.
- Il repository è **pubblico**: trascrizioni complete e fotogrammi dei video restano in
  `fonti/_media/`, esclusa da git. Nelle schede vanno link e minutaggi, non immagini di terzi.
  Le immagini nostre (render, FEA) vanno in `schede/img/`.
