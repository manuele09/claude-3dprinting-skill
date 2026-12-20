---
argomento: Cerniere stampabili
sinonimi: [cerniera, cerniera circolare, cerniera a molla, spring hinge, circular hinge, cardine, snodo, articolazione, hinge, printable hinge, print-in-place hinge, pin hinge, cerniera a perno, nub hinge, cerniera a sfere, cerniera a scatto, snap hinge, living hinge, cerniera integrale, cerniera a film, compliant hinge, cerniera flessibile, cerniera a intagli, kerf hinge, lattice hinge, cerniera conica, cone hinge, cerniera a coni, cerniera verticale, cerniera con vite, fastener hinge, coperchio incernierato]
fonti: [7JhjhgjchfM, BWsUk1xSSn4, TiEyFle6lTM]
regole: [orientamento-e-carichi]
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Cerniere stampabili

- **Cosa risolve:** unire due parti che ruotano l'una rispetto all'altra, stampate insieme (print-in-place) o separate, scegliendo il tipo di cerniera in base a smontabilità, gioco, durata e materiale.
- **Processo:** FDM, senza supporti; le cerniere stampate in posizione dipendono dalla capacità di fare ponti e dal gioco tarato sulla stampante.
- **Fonti:** [Maker's Muse, "How to design 3D Printable Hinges - Make moving parts!"](../fonti/youtube/7JhjhgjchfM.md): cinque tipi, da [1:20](https://youtu.be/7JhjhgjchfM?t=80) a [6:59](https://youtu.be/7JhjhgjchfM?t=419). [Slant 3D, "How-to Design Print in Place Hinges"](../fonti/youtube/BWsUk1xSSn4.md) (link `BWsUk1xSSn4`): cerniere flessibili, a perno e a coni con asse verticale o coricate, da [0:26](https://youtu.be/BWsUk1xSSn4?t=26) a [7:21](https://youtu.be/BWsUk1xSSn4?t=441). [Slant 3D, "5 Living Hinges for Mass Production 3D Printing"](../fonti/youtube/TiEyFle6lTM.md) (link `TiEyFle6lTM`): cerniere flessibili a deformazione distribuita (circolare, dentata, a molla) e perno stampato in piedi o coricato, da [0:11](https://youtu.be/TiEyFle6lTM?t=11) a [5:13](https://youtu.be/TiEyFle6lTM?t=313).
- **Regole richiamate:** [orientamento e carichi](../regole/orientamento-e-carichi.md).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## Il pezzo finale

Non c'è una cerniera unica ma cinque costruzioni, tutte prese dallo stampaggio a iniezione e adattate alla stampa 3D **[P]** [0:48](https://youtu.be/7JhjhgjchfM?t=48). Nel video tutte le cerniere stampate in posizione hanno **l'asse parallelo al piatto** e le due parti stese sul piatto **[V]** [1:45](https://youtu.be/7JhjhgjchfM?t=105), [2:31](https://youtu.be/7JhjhgjchfM?t=151). Quando l'asse deve essere **perpendicolare al piatto** (scatola stampata in piedi) servono le cerniere a coni, nella sezione sotto la tabella **[P] [3:01](https://youtu.be/BWsUk1xSSn4?t=181), [3:26](https://youtu.be/BWsUk1xSSn4?t=206).

| Tipo | Costruzione | Smontabile | Quando |
|---|---|---|---|
| **A perno** (pin hinge) | Una parte ha una cavità, l'altra un perno che la attraversa al centro, separati da un gioco costante **[P]** [1:37](https://youtu.be/7JhjhgjchfM?t=97). La nocca dell'una entra in un incavo dell'altra **[V]** [1:38](https://youtu.be/7JhjhgjchfM?t=98) | No, resta bloccata per sempre **[P]** [1:58](https://youtu.be/7JhjhgjchfM?t=118), [3:39](https://youtu.be/7JhjhgjchfM?t=219) | Snodi di modelli articolati, cingoli **[P]** [2:02](https://youtu.be/7JhjhgjchfM?t=122), [2:17](https://youtu.be/7JhjhgjchfM?t=137); scatole e contenitori **[P] [2:43](https://youtu.be/BWsUk1xSSn4?t=163). Va stampata con l'asse nel piano degli strati e fatta massiccia **[P] [2:27](https://youtu.be/BWsUk1xSSn4?t=147), [2:47](https://youtu.be/BWsUk1xSSn4?t=167) |
| **A sfere** (nub hinge) | Variante della precedente: al posto del perno passante, due piccole semisfere che si incastrano in sedi corrispondenti **[P]** [2:36](https://youtu.be/7JhjhgjchfM?t=156), [3:12](https://youtu.be/7JhjhgjchfM?t=192). Nel video una forcella a U con la linguetta dell'altra parte in mezzo **[V]** [2:31](https://youtu.be/7JhjhgjchfM?t=151), [3:20](https://youtu.be/7JhjhgjchfM?t=200) | Sì, se il materiale ha spazio per flettere: si stampa in posizione o si assembla a scatto **[P]** [3:01](https://youtu.be/7JhjhgjchfM?t=181), [3:32](https://youtu.be/7JhjhgjchfM?t=212) | Parti da separare e rimontare; scatole con coperchio **[P]** [2:36](https://youtu.be/7JhjhgjchfM?t=156) |
| **Integrale** (living hinge) | Un velo sottile di plastica unisce le due parti e si piega deformandosi **[P]** [4:05](https://youtu.be/7JhjhgjchfM?t=245). Le due parti hanno bordi smussati a 45° verso il velo: quando lo smusso si chiude la piega si ferma **[P]** [4:28](https://youtu.be/7JhjhgjchfM?t=268). Nel video il velo è sul lato del piatto **[V]** [3:47](https://youtu.be/7JhjhgjchfM?t=227); va stampato a contatto con il piatto **[P] [0:27](https://youtu.be/BWsUk1xSSn4?t=27); per un'altra fonte solo sul fianco (vedi Divergenze) **[P]** [1:02](https://youtu.be/TiEyFle6lTM?t=62) | — | Solo con materiali flessibili (nylon nel video): piegandosi quasi di 180°, non va con la maggior parte dei PLA e fatica anche l'ABS; tecnica avanzata **[P]** [4:14](https://youtu.be/7JhjhgjchfM?t=254), [4:22](https://youtu.be/7JhjhgjchfM?t=262), [4:38](https://youtu.be/7JhjhgjchfM?t=278), [6:04](https://youtu.be/7JhjhgjchfM?t=364). Si affatica: poche centinaia di cicli anche a iniezione **[P]** [4:49](https://youtu.be/7JhjhgjchfM?t=289), [0:30](https://youtu.be/TiEyFle6lTM?t=30); non regge escursioni ampie e la piega concentrata in un punto è "cattiva ingegneria" **[P]** [0:39](https://youtu.be/TiEyFle6lTM?t=39), [1:13](https://youtu.be/TiEyFle6lTM?t=73). Per la serie in TPU o polipropilene **[P]** [0:52](https://youtu.be/TiEyFle6lTM?t=52). Il PLA piegato oltre un certo punto si spezza o resta segnato da una piega e poi cede; meglio il PETG, oppure in PLA una lamina lunga che si curva ad ansa ampia **[P] [0:38](https://youtu.be/BWsUk1xSSn4?t=38), [0:48](https://youtu.be/BWsUk1xSSn4?t=48) |
| **A intagli** (kerf o lattice hinge, dalla falegnameria) | La zona di piega è tagliata da molte fessure parallele sfalsate: ogni listello tra le fessure **torce** invece di piegarsi **[P] [1:26](https://youtu.be/BWsUk1xSSn4?t=86), [1:38](https://youtu.be/BWsUk1xSSn4?t=98), [2:52](https://youtu.be/TiEyFle6lTM?t=172), [3:09](https://youtu.be/TiEyFle6lTM?t=189). Nel video una serpentina tra due scatole, stesa sul piatto **[V] [1:45](https://youtu.be/BWsUk1xSSn4?t=105) | — | Angoli stretti con poco materiale invece di una lunga lamina; affidabile e regge moltissimi cicli **[P] [1:30](https://youtu.be/BWsUk1xSSn4?t=90), [2:02](https://youtu.be/BWsUk1xSSn4?t=122), [3:37](https://youtu.be/TiEyFle6lTM?t=217): il moto è distribuito, nessun punto porta tutta la forza **[P]** [3:37](https://youtu.be/TiEyFle6lTM?t=217). Va disegnata sul raggio attorno a cui deve piegarsi; i listelli possono essere tozzi **[P]** [3:23](https://youtu.be/TiEyFle6lTM?t=203), [3:31](https://youtu.be/TiEyFle6lTM?t=211). Un po' più laboriosa da modellare **[P] [1:49](https://youtu.be/BWsUk1xSSn4?t=109) |
| **A leva** (clasp) | Un braccio sottile fa da leva attorno a un fulcro; il gancio in punta cade in un incavo dell'altra parte e si libera premendo un pulsante, come la fibbia di uno zaino **[P]** [5:08](https://youtu.be/7JhjhgjchfM?t=308), [5:24](https://youtu.be/7JhjhgjchfM?t=324), [5:42](https://youtu.be/7JhjhgjchfM?t=342) | Sì; le parti si stampano **separate** **[V]** [5:21](https://youtu.be/7JhjhgjchfM?t=321) | Chiusure; va bene anche con PLA, ABS, PETG **[P]** [6:00](https://youtu.be/7JhjhgjchfM?t=360). È più un incastro a scatto che una cerniera **[D]** |
| **Con vite** (fastener hinge) | Foro con gioco per la vite e dado dall'altro lato, meglio autobloccante; oppure foro più stretto dal lato ricevente, da maschiare o in cui forzare la vite **[P]** [6:25](https://youtu.be/7JhjhgjchfM?t=385), [6:33](https://youtu.be/7JhjhgjchfM?t=393) | Sì | Cerniere robuste e di lunga durata: molto più resistenti di tutte quelle stampate in posizione, al prezzo di viteria in più **[P]** [6:13](https://youtu.be/7JhjhgjchfM?t=373), [6:50](https://youtu.be/7JhjhgjchfM?t=410) |

### Cerniere flessibili a deformazione distribuita

Invece di un velo che si piega in un punto, si dà allo sforzo **più materiale su cui distribuirsi**: meno usura, spesso con ritorno elastico **[P]** [1:20](https://youtu.be/TiEyFle6lTM?t=80), [1:30](https://youtu.be/TiEyFle6lTM?t=90). Il video non mostra come sono orientate sul piatto; conviene stamparle sul fianco, con il profilo della cerniera nel piano del piatto, così anello e serpentina flettono lungo i filamenti e non tra gli strati **[D]** (vedi [orientamento e carichi](../regole/orientamento-e-carichi.md)).

| Variante | Costruzione | Pregi e limiti |
|---|---|---|
| **Circolare** | Le due piastre sono unite da un anello a parete sottile al posto del velo **[V]** [1:31](https://youtu.be/TiEyFle6lTM?t=91), [1:45](https://youtu.be/TiEyFle6lTM?t=105) | La flessione si spalma su tutto l'anello **[P]** [1:30](https://youtu.be/TiEyFle6lTM?t=90). Escursione minore, ma fa da **molla**: un coperchio si richiude da solo **[P]** [1:38](https://youtu.be/TiEyFle6lTM?t=98), [1:40](https://youtu.be/TiEyFle6lTM?t=100) |
| **Circolare dentata** | L'anello è alleggerito da scanalature radiali interne ripetute in serie circolare, a "denti" **[P]** [1:57](https://youtu.be/TiEyFle6lTM?t=117); **[V]** [1:56](https://youtu.be/TiEyFle6lTM?t=116) | Più flessibile e più durevole, con ritorno elastico; **profondità e numero** delle scanalature regolano il comportamento **[P]** [1:57](https://youtu.be/TiEyFle6lTM?t=117), [2:03](https://youtu.be/TiEyFle6lTM?t=123). L'anello sporge dal profilo del pezzo **[P]** [2:18](https://youtu.be/TiEyFle6lTM?t=138) |
| **A molla** (serpentina) | Tra le due piastre una lamina ripiegata più volte a zig-zag **[V]** [2:25](https://youtu.be/TiEyFle6lTM?t=145), [2:31](https://youtu.be/TiEyFle6lTM?t=151) | Flessibilità con molta meno sporgenza; nessun tratto flette molto, quindi poca usura; adatta a dita di pinze robotiche e a più snodi lungo un pezzo lungo e sottile **[P]** [2:18](https://youtu.be/TiEyFle6lTM?t=138), [2:21](https://youtu.be/TiEyFle6lTM?t=141), [2:28](https://youtu.be/TiEyFle6lTM?t=148), [2:34](https://youtu.be/TiEyFle6lTM?t=154) |

### Cerniera a perno stampata in piedi o coricata

Perno e sede stampati insieme, senza assemblaggio **[P]** [3:46](https://youtu.be/TiEyFle6lTM?t=226), [4:12](https://youtu.be/TiEyFle6lTM?t=252). Due orientamenti **[P]** [4:16](https://youtu.be/TiEyFle6lTM?t=256):
- **asse verticale**: rotazione liscia, circolare e precisa; difficile da progettare, bisogna smussare o raccordare le superfici affacciate perché gli strati non cadano sull'altra parte **[P]** [4:21](https://youtu.be/TiEyFle6lTM?t=261), [4:26](https://youtu.be/TiEyFle6lTM?t=266); **[V]** raccordo [4:26](https://youtu.be/TiEyFle6lTM?t=266). È più debole a torsione perché gli strati sono orizzontali: si compensa facendola spessa **[P]** [4:32](https://youtu.be/TiEyFle6lTM?t=272), [4:37](https://youtu.be/TiEyFle6lTM?t=277) (come il cono passante **[P] [3:57](https://youtu.be/BWsUk1xSSn4?t=237)**);
- **asse orizzontale**: se la cerniera è molto piccola, perché gli strati attraversano l'asse e il pezzo è robusto come uno pieno **[P]** [4:43](https://youtu.be/TiEyFle6lTM?t=283), [4:46](https://youtu.be/TiEyFle6lTM?t=286); la rotazione però è ruvida perché il perno si affloscia e diventa un po' ovale: va per applicazioni economiche o porte grandi, dove la leva vince l'attrito **[P]** [4:54](https://youtu.be/TiEyFle6lTM?t=294), [5:00](https://youtu.be/TiEyFle6lTM?t=300), [5:02](https://youtu.be/TiEyFle6lTM?t=302).

**Costo in serie:** la cerniera integrale non aggiunge costo; quella stampata in posizione può alzare gli scarti se non è progettata bene **[P]** [5:34](https://youtu.be/TiEyFle6lTM?t=334), [5:37](https://youtu.be/TiEyFle6lTM?t=337).

### Cerniere a coni, con asse perpendicolare al piatto

Servono quando la cerniera va stampata **in piedi**, con entrambe le parti appoggiate sul piatto e l'asse verticale **[P] [3:01](https://youtu.be/BWsUk1xSSn4?t=181), [3:45](https://youtu.be/BWsUk1xSSn4?t=225)**. Il perno è sostituito da coni, che si stampano senza ponti **[D]**.

| Variante | Costruzione | Pregi e limiti |
|---|---|---|
| **Cono passante** | La sede della nocca si allarga a cono verso l'interno, e il perno conico dell'altra parte non può più uscire: tutto print-in-place, rotazione libera, nessun gioco laterale **[P] [3:26](https://youtu.be/BWsUk1xSSn4?t=206), [3:36](https://youtu.be/BWsUk1xSSn4?t=216)** | È la più debole: gli strati sono perpendicolari all'asse e la nocca a sbalzo fa da leva, torcendo si stacca; compensa con sezioni grandi e massicce **[P] [3:57](https://youtu.be/BWsUk1xSSn4?t=237)** |
| **Doppio cono** | Due coni corti, uno in alto e uno in basso, che entrano di pochi millimetri nella nocca dell'altra parte **[P] [4:10](https://youtu.be/BWsUk1xSSn4?t=250), [4:39](https://youtu.be/BWsUk1xSSn4?t=279)** | Nessun braccio di leva: contatto robusto che non si rompe **[P] [4:18](https://youtu.be/BWsUk1xSSn4?t=258)**. Ma il cono superiore sporge sopra l'altra nocca: lo sbalzo si appoggia sull'altra parte e le due nocche si fondono **[P] [4:56](https://youtu.be/BWsUk1xSSn4?t=296), [5:10](https://youtu.be/BWsUk1xSSn4?t=310)**; si vede la superficie sporca all'interno **[V] [6:05](https://youtu.be/BWsUk1xSSn4?t=365)** |
| **Doppio cono raccordato** | Il cono scende e risale e poi scende di nuovo: le due metà si fondono in un profilo a V, senza sbalzi, e la base smussata impedisce che la parte centrale si stacchi **[P] [5:25](https://youtu.be/BWsUk1xSSn4?t=325), [5:36](https://youtu.be/BWsUk1xSSn4?t=336)**; profilo a V visibile nel modello **[V] [5:52](https://youtu.be/BWsUk1xSSn4?t=352)** | Senza sbalzi e robusta **[P] [5:25](https://youtu.be/BWsUk1xSSn4?t=325)** |
| **Coni alterni** | Un cono sul fondo di una nocca e uno sulla cima dell'altra, così che nessuna parte cada sull'altra **[P] [5:46](https://youtu.be/BWsUk1xSSn4?t=346)** | Solo "tetti" verticali, molto più affidabile da stampare **[P] [5:54](https://youtu.be/BWsUk1xSSn4?t=354)** |
| **Coni coricati** | La cerniera a doppio cono stampata **sul fianco**, con l'asse parallelo al piatto: i coni stanno nel piano e non hanno sbalzi **[P] [6:13](https://youtu.be/BWsUk1xSSn4?t=373)** | Precisa e robusta, adatta a parti con giochi stretti, ma vincola l'orientamento del pezzo **[P] [6:22](https://youtu.be/BWsUk1xSSn4?t=382), [6:37](https://youtu.be/BWsUk1xSSn4?t=397)** |

Le preferite dall'autore: la cerniera flessibile (a lamina o a intagli) e quella a coni coricata **[P] [7:02](https://youtu.be/BWsUk1xSSn4?t=422)**.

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
| Perno della cerniera a perno **nel piano degli strati** | Se l'asse attraversa gli strati, il perno si strappa tra uno strato e l'altro | [P] [2:27](https://youtu.be/BWsUk1xSSn4?t=147), [2:30](https://youtu.be/BWsUk1xSSn4?t=150), [4:46](https://youtu.be/TiEyFle6lTM?t=286) |
| Anello o serpentina al posto del velo | La deformazione si distribuisce: meno usura e ritorno elastico | [P] [1:30](https://youtu.be/TiEyFle6lTM?t=90), [2:28](https://youtu.be/TiEyFle6lTM?t=148) |
| Scanalature nell'anello della cerniera circolare | Profondità e numero regolano il comportamento della cerniera | [P] [2:03](https://youtu.be/TiEyFle6lTM?t=123) |
| Nocche massicce, non sottili | Le cerniere troppo fini perdono gli anelli esterni: lo spessore compensa la debole adesione tra strati | [P] [2:47](https://youtu.be/BWsUk1xSSn4?t=167), [2:58](https://youtu.be/BWsUk1xSSn4?t=178); cono passante [P] [3:57](https://youtu.be/BWsUk1xSSn4?t=237) |
| Coni al posto del perno nelle cerniere verticali | Trattengono le parti in posizione senza gioco laterale [P]; non c'è un ponte sopra il perno [D] | [P] [3:36](https://youtu.be/BWsUk1xSSn4?t=216) |
| Coni corti, pochi millimetri | Nessun braccio di leva sul punto di contatto | [P] [4:18](https://youtu.be/BWsUk1xSSn4?t=258), [4:39](https://youtu.be/BWsUk1xSSn4?t=279) |
| Nessuna superficie di una parte appoggiata sull'altra | Lo sbalzo che cade sull'altra nocca la usa come supporto e le salda | [P] [5:04](https://youtu.be/BWsUk1xSSn4?t=304), [5:10](https://youtu.be/BWsUk1xSSn4?t=310), [5:54](https://youtu.be/BWsUk1xSSn4?t=354) |
| Geometria che non dipende dalle impostazioni dello slicer | Su un'altra stampante o con un altro materiale gli sbalzi interni cambiano; una cerniera ben progettata funziona con qualunque strato, riempimento e materiale | [P] [6:47](https://youtu.be/BWsUk1xSSn4?t=407), [8:04](https://youtu.be/BWsUk1xSSn4?t=484) |

**Dati detti nel video** (non misure di una prova; stampante e materiale delle cerniere a perno e a sfere non dichiarati):
- gioco radiale della cerniera a perno: **0,3 mm**, "funziona molto bene" **[P]** [1:54](https://youtu.be/7JhjhgjchfM?t=114);
- gioco della cerniera a sfere: **0,2 mm**, detto a memoria ("maybe") **[P]** [3:22](https://youtu.be/7JhjhgjchfM?t=202);
- foro da maschiare per una vite M3: **2,5 mm** **[P]** [6:41](https://youtu.be/7JhjhgjchfM?t=401).

## Ricetta parametrica

La ricetta è una **ricostruzione [D]**: il video mostra i modelli finiti in Fusion 360 ma non la modellazione. Sono marcati solo i passi con una fonte diversa.

**Scelta del tipo** [D], dalle tabelle sopra: non si smonta → a perno; deve richiudersi da sola o piegarsi spesso in PLA/PETG → circolare dentata o a molla (la seconda se l'anello sporge troppo); si smonta o si assembla → a sfere; si piega una volta o poche → integrale, solo in materiale flessibile; si piega spesso senza parti mobili → a intagli; asse perpendicolare al piatto → coni alterni o doppio cono raccordato; giochi stretti con asse parallelo al piatto → coni coricati; carico o tanti cicli → con vite.

**Parametri di input:** larghezza della cerniera `B`; angolo di apertura; smontabile o no; materiale; processo `h`, `w`, `n`; gioco `g` tarato con un provino.

**Proporzioni indicative [D]:**
- `g` di partenza circa `1,5·h` per il perno (0,3 mm con `h` = 0,2 coincide con il valore del video); un po' meno per le sfere, che devono tenere;
- diametro del perno almeno `4·w`, nocca attorno al gioco di almeno `n·w`;
- velo della cerniera integrale: 1–2 strati se il velo è orizzontale sul piatto.

**Passi (a perno, stampata in posizione):**
1. Le due parti stese sul piatto, asse della cerniera parallelo al piatto **[V]** [1:45](https://youtu.be/7JhjhgjchfM?t=105), [2:20](https://youtu.be/BWsUk1xSSn4?t=140); così il perno sta nel piano degli strati **[P]** [2:27](https://youtu.be/BWsUk1xSSn4?t=147).
2. Sulla parte A una nocca dal profilo arrotondato con il perno, sulla parte B l'incavo che la accoglie con la cavità del perno **[V]** [1:38](https://youtu.be/7JhjhgjchfM?t=98).
3. Gioco `g` costante tra perno e cavità e tra le facce affiancate delle due parti **[P]** [1:37](https://youtu.be/7JhjhgjchfM?t=97).
4. Sopra il perno la cavità chiude con un ponte: con ponti mediocri usa una sezione a goccia o a rombo nella parte alta della cavità, così da evitare il ponte orizzontale **[D]**.
5. Arrotonda la nocca con raggio centrato sull'asse, perché ruoti senza urtare l'incavo **[D]**.

**Passi (a sfere):** come sopra, ma al posto del perno due semisfere sulle facce interne della forcella e due sedi sulla linguetta, con gioco `g` **[V]** [3:20](https://youtu.be/7JhjhgjchfM?t=200). Se va assemblata a scatto, i bracci della forcella devono poter flettere: lunghi e non troppo spessi **[D]**.

**Passi (a coni alterni, asse verticale)** [D], ricostruzione: il video mostra i modelli finiti, non la modellazione.
1. Le due parti in piedi sul piatto, l'asse della cerniera verticale; nocche alternate lungo l'asse come nella cerniera a perno **[V] [3:35](https://youtu.be/BWsUk1xSSn4?t=215), [4:15](https://youtu.be/BWsUk1xSSn4?t=255)**.
2. Un cono alla base di una nocca e uno in cima all'altra, così che nessuna parte cada sull'altra **[P]** [5:46](https://youtu.be/BWsUk1xSSn4?t=346), [5:54](https://youtu.be/BWsUk1xSSn4?t=354). Orientali in modo che ogni superficie conica sporgente guardi in su e nessuna si appoggi sulla nocca sotto **[D]**.
3. Coni corti, profondi pochi millimetri **[P] [4:39](https://youtu.be/BWsUk1xSSn4?t=279)**; gioco `g` costante tra cono e sede e tra le facce affiancate delle nocche **[D]**.
4. Inclinazione del cono non più di 45° dalla verticale, perché la sede si stampi senza supporto **[D]**.
5. Nocche massicce: con l'asse verticale gli strati sono perpendicolari all'asse **[P] [3:57](https://youtu.be/BWsUk1xSSn4?t=237)**.

**Passi (integrale):** due piastre con bordi smussati a 45° verso il lato del piatto, unite in basso da un velo sottile **[V]** [3:47](https://youtu.be/7JhjhgjchfM?t=227), [4:28](https://youtu.be/7JhjhgjchfM?t=268). Lo smusso fissa l'angolo massimo di piega **[P]** [4:28](https://youtu.be/7JhjhgjchfM?t=268).

**Verifiche prima dell'STL:**
- stampa un provino della sola cerniera per tarare `g` **[D]** (il video dice solo di aumentarlo o ridurlo secondo la stampante **[P]** [3:22](https://youtu.be/7JhjhgjchfM?t=202));
- nessuna parte fusa: gioco ovunque almeno `g`, anche sulle facce affiancate **[D]**;
- primo strato: la zampa d'elefante può saldare le parti vicine al piatto, smussa i bordi in basso **[D]**.

## Varianti
- **Cerniera a sfere assemblata a scatto:** stessa geometria, parti stampate separate e unite flettendo la forcella **[P]** [3:08](https://youtu.be/7JhjhgjchfM?t=188).
- **Cerniera a lamina come ponte tra parti** stampate insieme: una lamina sottilissima tiene unite sul piatto più parti, che si staccano piegandola; così se una si stacca dal piatto fallisce tutta la stampa invece che metà **[P] [1:01](https://youtu.be/BWsUk1xSSn4?t=61)**.
- **Cerniera con vite autofilettante:** invece del dado, foro ridotto dal lato ricevente e vite forzata **[P]** [6:41](https://youtu.be/7JhjhgjchfM?t=401). Vedi anche gli inserti filettati quando ci sarà la scheda **[D]**.

## Esperienza

## Divergenze tra fonti
- **Cerniera a lamina in PLA.** Maker's Muse: non va con la maggior parte dei PLA, usa nylon [P] [4:38](https://youtu.be/7JhjhgjchfM?t=278). Slant 3D: il PLA si spezza o si segna, meglio PETG, ma in PLA funziona se la lamina è lunga e si piega ad ansa ampia [P] [0:48](https://youtu.be/BWsUk1xSSn4?t=48). Non si contraddicono: con PLA la lamina corta a 180° non va; vale la più specifica, Slant 3D, per lamine lunghe [D].

- **Orientamento della cerniera integrale.** Slant 3D (BWsUk1xSSn4): lamina stampata a contatto con il piatto [P] [0:27](https://youtu.be/BWsUk1xSSn4?t=27); Slant 3D (TiEyFle6lTM): la cerniera integrale classica si stampa solo sul fianco [P] [1:02](https://youtu.be/TiEyFle6lTM?t=62); Maker's Muse mostra il velo sul lato del piatto [V] [3:47](https://youtu.be/7JhjhgjchfM?t=227). Probabilmente si tratta di geometrie diverse (lamina lunga stesa contro velo corto tra due piastre) [D]: con il velo corto, sul fianco gli strati non vengono piegati tra loro [D].

## Dubbi aperti
- Slant 3D non dà spessore dell'anello, numero e profondità delle scanalature né il materiale delle cerniere circolari e a molla: vanno tarati con un provino.
- I giochi 0,3 e 0,2 mm non hanno stampante, ugello e altezza strato dichiarati: vanno tarati.
- Il video non dice quanti cicli regge una cerniera integrale in nylon stampato; anche a iniezione regge poche centinaia di aperture **[P]** [4:49](https://youtu.be/7JhjhgjchfM?t=289).
- Slant 3D non dà angolo dei coni, gioco né diametro delle cerniere a coni: vanno tarati con un provino.
- La cerniera a intagli regge "moltissimi cicli" [P] [2:02](https://youtu.be/BWsUk1xSSn4?t=122) senza un numero né il materiale; non è chiaro se in PLA.
- Non è detto come orientare gli strati del velo della cerniera integrale (linee parallele o perpendicolari alla piega).
