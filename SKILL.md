---
name: 3dprinting
description: Database di conoscenze per progettare pezzi da stampare in 3D (FDM), con schede per argomento (ganci, cerniere, incastri a scatto, molle, fori, inserti, tolleranze…) ricavate da video YouTube e guide, ognuna collegata al minuto della fonte. Usala PRIMA di text-to-cad:cad ogni volta che il pezzo è da stampare in FDM, quando l'utente chiede di progettare, migliorare o irrobustire un pezzo stampato, o come si progetta una feature per la stampa 3D (design for 3D printing, DfAM, printable hinge, snap-fit, print-in-place, wall hook, heat-set insert); anche per studiare un video di progettazione e ricavarne una scheda, o per aggiornare i canali YouTube monitorati. Non serve per slicing o invio alla stampante (text-to-cad:print3d).
---

# Progettare per la stampa 3D: database di conoscenze

Il database sta accanto a questo file. **Non leggerlo tutto**: apri solo ciò che serve.
`db` sta per `python3 strumenti/db.py`, da lanciare nella cartella di questo file.

| File | Contenuto | Quando aprirlo |
|---|---|---|
| `INDICE.md` | Schede e regole con sinonimi, canali monitorati, argomenti mancanti | Sempre, per primo |
| `schede/<argomento>.md` | Costruzione finale, feature e motivi, ricetta parametrica, fonti | Solo le pertinenti |
| `regole/<tema>.md` | Regole trasversali (orientamento, fori, pareti…) | Quando una scheda le richiama o la richiesta le tocca |
| `fonti/youtube/<id>.md`, `fonti/web/<slug>.md` | Cosa contiene una fonte studiata e a cosa ha contribuito | Per verificare una fonte o riprendere uno studio parziale |
| `fonti/lacune.md` | Argomenti mancanti e ricerche già fatte | Prima di cercare una fonte |
| `studia-video.md` | Come si studia una fonte e si scrive una scheda | Solo quando studi una fonte |

`fonti/registro.md` (storico delle fonti) e `fonti/cataloghi/` non si leggono: si interrogano con
`db trova`, `db stato`, `db cerca`.

## Procedura

1. **Indice.** Leggi `INDICE.md` e individua schede e regole pertinenti, anche per sinonimi
   (es. "clip" → incastri a scatto). Apri solo quelle.
2. **Copertura.** Dillo all'utente in una riga:
   - **coperta**: la scheda risponde → passo 5 (se l'utente chiede solo come si fa, rispondi
     dalla scheda citando i link ai minuti, senza modellare);
   - **parziale**: la scheda c'è ma non copre l'aspetto chiesto (variante, carico, materiale) →
     cerca una fonte solo per quell'aspetto (passo 3) e poi integra la scheda;
   - **mancante** → passo 3.
3. **Cerca una fonte**, senza scaricare nulla:
   1. in `fonti/lacune.md` guarda se l'argomento è già stato cercato: non ripetere le stesse ricerche;
   2. `db trova <parole inglesi>` con 2–3 formulazioni e sinonimi (`trova snap fit`, `trova clip`,
      `trova cantilever`): cerca nei titoli e nelle playlist dei canali monitorati;
   3. se non basta, `db cerca "<query inglese>"` su tutto YouTube (★ = canale monitorato);
   4. ogni risultato porta il suo stato: **studiato** → leggi la sua nota e le sue schede, non
      ristudiarlo; **parziale** → riprendi da dove dice la nota; **scartato per <argomento>** →
      non riproporlo per quell'argomento; **candidato** o **mai valutato** → proponibile.
   Proponi all'utente 2–3 fonti (titolo, canale, durata, perché) e **aspetta la sua scelta**.
   - Quelle che scarti dal titolo, o che l'utente rifiuta come non pertinenti:
     `db registra <id> --stato scartato --argomento "<arg>" --note "<motivo>"`.
   - Video citati da un'altra fonte che vale la pena vedere: `--stato candidato`.
   - Se non trovi nulla, o l'utente non vuole studiare una fonte:
     `db lacuna aggiungi "<arg>" --ricerche "<trova/cerca fatte>" --esito "…" --procedura "…"`,
     poi procedi con le regole trasversali e la tua conoscenza generale, tutto **[D]**, e dillo.
4. **Studia la fonte scelta** seguendo `studia-video.md`: finisce con `db chiudi`, che aggiorna
   registro, nota, lacune e indice e lancia `db verifica`.
5. **Modella con text-to-cad** (skill `text-to-cad:cad`): build123d, pezzo già orientato come si
   stampa, parametri in testa allo script. Gli script dei progetti dell'utente vanno **fuori da
   questo repository** (che è pubblico): in una cartella di progetto dell'utente.
   - Misure: dai requisiti dell'utente (vite, carico, ingombri) e dal processo: `h` altezza
     strato, `w` larghezza linea, `n` perimetri, materiale; predefiniti 0.2 / 0.4 / 3 / PLA.
   - Stampabilità: `cad model dfm <id> --process printing --technology fdm --material <m>
     --layer-height <h> --nozzle <w>`; per scegliere l'orientamento, l'opzione `--candidates`.
   - Resistenza, se il pezzo porta carico: `text-to-cad:fea`. Tratta il materiale come isotropo:
     serve a confrontare varianti, non a garantire la tenuta tra gli strati.
6. **Chiudi il ciclo.** Se il progetto o la stampa rivelano qualcosa che la scheda non diceva,
   aggiungilo alla sezione "Esperienza" della scheda, con data: **[C]** se viene da CAD/DFM/FEA,
   **[E]** se da una stampa (e porta lo `stato` del frontmatter a `provata-stampa`). Scrivi la
   lezione in forma generale, senza dettagli personali dell'utente. Poi `db verifica`.

Aggiornare i canali: `db aggiorna` (incrementale; `--completo` una volta al mese), poi segnala
all'utente solo i video nuovi pertinenti alla progettazione. Aggiungere un canale:
`db catalogo <url-canale> fonti/cataloghi/<nome>.md --nome "<Nome>" --note "<a cosa serve>"`, poi `db indice`.

Git: dopo aver scritto o corretto schede, commit locale; push solo su richiesta dell'utente.

## Regole che valgono sempre

- Ogni conoscenza è collegata alla sua fonte: [P] detto, [V] visto, [M] misurato hanno il link al
  minuto; [D] dedotto, [C] verificato in CAD, [E] verificato stampando. Se non trovi un passaggio
  nella fonte, è [D]. Dettagli in `studia-video.md`.
- Solo la costruzione finale, niente quote del pezzo d'esempio, niente materiale di terzi nel
  repository, niente Shorts come fonte.
