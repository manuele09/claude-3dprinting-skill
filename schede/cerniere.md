---
argomento: Cerniere stampabili
sinonimi: [cerniera, cardine, snodo, articolazione, hinge, printable hinge, print-in-place hinge, pin hinge, cerniera a perno, nub hinge, cerniera a sfere, cerniera a scatto, snap hinge, living hinge, cerniera integrale, cerniera a film, cerniera con vite, fastener hinge, coperchio incernierato]
fonti: [7JhjhgjchfM]
regole: [orientamento-e-carichi]
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Cerniere stampabili

- **Cosa risolve:** unire due parti che ruotano l'una rispetto all'altra, stampate insieme (print-in-place) o separate, scegliendo il tipo di cerniera in base a smontabilità, gioco, durata e materiale.
- **Processo:** FDM, senza supporti; le cerniere stampate in posizione dipendono dalla capacità di fare ponti e dal gioco tarato sulla stampante.
- **Fonti:** [Maker's Muse, "How to design 3D Printable Hinges - Make moving parts!"](../fonti/youtube/7JhjhgjchfM.md): cinque tipi, da [1:20](https://youtu.be/7JhjhgjchfM?t=80) a [6:59](https://youtu.be/7JhjhgjchfM?t=419).
- **Regole richiamate:** [orientamento e carichi](../regole/orientamento-e-carichi.md).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## Il pezzo finale

Non c'è una cerniera unica ma cinque costruzioni, tutte prese dallo stampaggio a iniezione e adattate alla stampa 3D **[P]** [0:48](https://youtu.be/7JhjhgjchfM?t=48). Nel video tutte le cerniere stampate in posizione hanno **l'asse parallelo al piatto** e le due parti stese sul piatto **[V]** [1:45](https://youtu.be/7JhjhgjchfM?t=105), [2:31](https://youtu.be/7JhjhgjchfM?t=151).

| Tipo | Costruzione | Smontabile | Quando |
|---|---|---|---|
| **A perno** (pin hinge) | Una parte ha una cavità, l'altra un perno che la attraversa al centro, separati da un gioco costante **[P]** [1:37](https://youtu.be/7JhjhgjchfM?t=97). La nocca dell'una entra in un incavo dell'altra **[V]** [1:38](https://youtu.be/7JhjhgjchfM?t=98) | No, resta bloccata per sempre **[P]** [1:58](https://youtu.be/7JhjhgjchfM?t=118), [3:39](https://youtu.be/7JhjhgjchfM?t=219) | Snodi di modelli articolati, cingoli **[P]** [2:02](https://youtu.be/7JhjhgjchfM?t=122), [2:17](https://youtu.be/7JhjhgjchfM?t=137) |
| **A sfere** (nub hinge) | Variante della precedente: al posto del perno passante, due piccole semisfere che si incastrano in sedi corrispondenti **[P]** [2:36](https://youtu.be/7JhjhgjchfM?t=156), [3:12](https://youtu.be/7JhjhgjchfM?t=192). Nel video una forcella a U con la linguetta dell'altra parte in mezzo **[V]** [2:31](https://youtu.be/7JhjhgjchfM?t=151), [3:20](https://youtu.be/7JhjhgjchfM?t=200) | Sì, se il materiale ha spazio per flettere: si stampa in posizione o si assembla a scatto **[P]** [3:01](https://youtu.be/7JhjhgjchfM?t=181), [3:32](https://youtu.be/7JhjhgjchfM?t=212) | Parti da separare e rimontare; scatole con coperchio **[P]** [2:36](https://youtu.be/7JhjhgjchfM?t=156) |
| **Integrale** (living hinge) | Un velo sottile di plastica unisce le due parti e si piega deformandosi **[P]** [4:05](https://youtu.be/7JhjhgjchfM?t=245). Le due parti hanno bordi smussati a 45° verso il velo: quando lo smusso si chiude la piega si ferma **[P]** [4:28](https://youtu.be/7JhjhgjchfM?t=268). Nel video il velo è sul lato del piatto **[V]** [3:47](https://youtu.be/7JhjhgjchfM?t=227) | — | Solo con materiali flessibili (nylon nel video): piegandosi quasi di 180°, non va con la maggior parte dei PLA e fatica anche l'ABS; tecnica avanzata **[P]** [4:14](https://youtu.be/7JhjhgjchfM?t=254), [4:22](https://youtu.be/7JhjhgjchfM?t=262), [4:38](https://youtu.be/7JhjhgjchfM?t=278), [6:04](https://youtu.be/7JhjhgjchfM?t=364). Si affatica: poche centinaia di cicli anche a iniezione **[P]** [4:49](https://youtu.be/7JhjhgjchfM?t=289) |
| **A leva** (clasp) | Un braccio sottile fa da leva attorno a un fulcro; il gancio in punta cade in un incavo dell'altra parte e si libera premendo un pulsante, come la fibbia di uno zaino **[P]** [5:08](https://youtu.be/7JhjhgjchfM?t=308), [5:24](https://youtu.be/7JhjhgjchfM?t=324), [5:42](https://youtu.be/7JhjhgjchfM?t=342) | Sì; le parti si stampano **separate** **[V]** [5:21](https://youtu.be/7JhjhgjchfM?t=321) | Chiusure; va bene anche con PLA, ABS, PETG **[P]** [6:00](https://youtu.be/7JhjhgjchfM?t=360). È più un incastro a scatto che una cerniera **[D]** |
| **Con vite** (fastener hinge) | Foro con gioco per la vite e dado dall'altro lato, meglio autobloccante; oppure foro più stretto dal lato ricevente, da maschiare o in cui forzare la vite **[P]** [6:25](https://youtu.be/7JhjhgjchfM?t=385), [6:33](https://youtu.be/7JhjhgjchfM?t=393) | Sì | Cerniere robuste e di lunga durata: molto più resistenti di tutte quelle stampate in posizione, al prezzo di viteria in più **[P]** [6:13](https://youtu.be/7JhjhgjchfM?t=373), [6:50](https://youtu.be/7JhjhgjchfM?t=410) |

## Le feature e il loro motivo

| Feature | Perché | Fonte |
|---|---|---|
| Gioco piccolo e costante tra perno e cavità | Poco gioco torsionale: la cerniera risulta precisa | [P] [2:08](https://youtu.be/7JhjhgjchfM?t=128) |
| Gioco da tarare sulla propria stampante | La parte sopra il gioco si stampa come un **ponte**: con ponti scarsi serve più gioco | [P] [1:47](https://youtu.be/7JhjhgjchfM?t=107), [2:21](https://youtu.be/7JhjhgjchfM?t=141) |
| Semisfere al posto del perno passante | Si stampano senza supporti e, lasciando flettere il materiale, la cerniera si apre e si richiude | [P] [3:12](https://youtu.be/7JhjhgjchfM?t=192), [3:32](https://youtu.be/7JhjhgjchfM?t=212) |
| Smussi a 45° accanto al velo della cerniera integrale | Dove la sezione si ingrossa la piega si arresta: fanno da fine corsa | [P] [4:28](https://youtu.be/7JhjhgjchfM?t=268) |
| Velo molto sottile | È la sottigliezza che permette alla plastica di piegarsi; negli oggetti stampati a iniezione il velo è circa 0,3 mm | [P] [4:05](https://youtu.be/7JhjhgjchfM?t=245); spessore [V] [4:05](https://youtu.be/7JhjhgjchfM?t=245) |
| Braccio sottile nella chiusura a leva | Il braccio deve flettere per fare da leva sul fulcro | [P] [5:15](https://youtu.be/7JhjhgjchfM?t=315) |
| Dado autobloccante o foro maschiato | La vite non si svita con il movimento della cerniera **[D]**; il foro più stretto permette di maschiare la plastica | [P] [6:33](https://youtu.be/7JhjhgjchfM?t=393) |

**Dati detti nel video** (non misure di una prova; stampante e materiale delle cerniere a perno e a sfere non dichiarati):
- gioco radiale della cerniera a perno: **0,3 mm**, "funziona molto bene" **[P]** [1:54](https://youtu.be/7JhjhgjchfM?t=114);
- gioco della cerniera a sfere: **0,2 mm**, detto a memoria ("maybe") **[P]** [3:22](https://youtu.be/7JhjhgjchfM?t=202);
- foro da maschiare per una vite M3: **2,5 mm** **[P]** [6:41](https://youtu.be/7JhjhgjchfM?t=401).

## Ricetta parametrica

La ricetta è una **ricostruzione [D]**: il video mostra i modelli finiti in Fusion 360 ma non la modellazione. Sono marcati solo i passi con una fonte diversa.

**Scelta del tipo** [D], dalla tabella sopra: non si smonta → a perno; si smonta o si assembla → a sfere; si piega una volta o poche → integrale, solo in materiale flessibile; carico o tanti cicli → con vite.

**Parametri di input:** larghezza della cerniera `B`; angolo di apertura; smontabile o no; materiale; processo `h`, `w`, `n`; gioco `g` tarato con un provino.

**Proporzioni indicative [D]:**
- `g` di partenza circa `1,5·h` per il perno (0,3 mm con `h` = 0,2 coincide con il valore del video); un po' meno per le sfere, che devono tenere;
- diametro del perno almeno `4·w`, nocca attorno al gioco di almeno `n·w`;
- velo della cerniera integrale: 1–2 strati se il velo è orizzontale sul piatto.

**Passi (a perno, stampata in posizione):**
1. Le due parti stese sul piatto, asse della cerniera parallelo al piatto **[V]** [1:45](https://youtu.be/7JhjhgjchfM?t=105).
2. Sulla parte A una nocca dal profilo arrotondato con il perno, sulla parte B l'incavo che la accoglie con la cavità del perno **[V]** [1:38](https://youtu.be/7JhjhgjchfM?t=98).
3. Gioco `g` costante tra perno e cavità e tra le facce affiancate delle due parti **[P]** [1:37](https://youtu.be/7JhjhgjchfM?t=97).
4. Sopra il perno la cavità chiude con un ponte: con ponti mediocri usa una sezione a goccia o a rombo nella parte alta della cavità, così da evitare il ponte orizzontale **[D]**.
5. Arrotonda la nocca con raggio centrato sull'asse, perché ruoti senza urtare l'incavo **[D]**.

**Passi (a sfere):** come sopra, ma al posto del perno due semisfere sulle facce interne della forcella e due sedi sulla linguetta, con gioco `g` **[V]** [3:20](https://youtu.be/7JhjhgjchfM?t=200). Se va assemblata a scatto, i bracci della forcella devono poter flettere: lunghi e non troppo spessi **[D]**.

**Passi (integrale):** due piastre con bordi smussati a 45° verso il lato del piatto, unite in basso da un velo sottile **[V]** [3:47](https://youtu.be/7JhjhgjchfM?t=227), [4:28](https://youtu.be/7JhjhgjchfM?t=268). Lo smusso fissa l'angolo massimo di piega **[P]** [4:28](https://youtu.be/7JhjhgjchfM?t=268).

**Verifiche prima dell'STL:**
- stampa un provino della sola cerniera per tarare `g` **[D]** (il video dice solo di aumentarlo o ridurlo secondo la stampante **[P]** [3:22](https://youtu.be/7JhjhgjchfM?t=202));
- nessuna parte fusa: gioco ovunque almeno `g`, anche sulle facce affiancate **[D]**;
- primo strato: la zampa d'elefante può saldare le parti vicine al piatto, smussa i bordi in basso **[D]**.

## Varianti
- **Cerniera a sfere assemblata a scatto:** stessa geometria, parti stampate separate e unite flettendo la forcella **[P]** [3:08](https://youtu.be/7JhjhgjchfM?t=188).
- **Cerniera con vite autofilettante:** invece del dado, foro ridotto dal lato ricevente e vite forzata **[P]** [6:41](https://youtu.be/7JhjhgjchfM?t=401). Vedi anche gli inserti filettati quando ci sarà la scheda **[D]**.

## Esperienza

## Divergenze tra fonti

## Dubbi aperti
- I giochi 0,3 e 0,2 mm non hanno stampante, ugello e altezza strato dichiarati: vanno tarati.
- Il video non dice quanti cicli regge una cerniera integrale in nylon stampato; anche a iniezione regge poche centinaia di aperture **[P]** [4:49](https://youtu.be/7JhjhgjchfM?t=289).
- Non è detto come orientare gli strati del velo della cerniera integrale (linee parallele o perpendicolari alla piega).
