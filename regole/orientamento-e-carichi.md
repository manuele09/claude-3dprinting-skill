---
tema: Orientamento e carichi
sinonimi: [anisotropia, strati, layer, adesione tra strati, layer adhesion, fori e viti, sezioni piene, concentrazione degli sforzi, nervature, micro-feature, spigoli a lama, stampa inclinata, 45 gradi, print orientation, linee di ritiro, shrink lines, microstrutture, pareti indotte, ribs, fessure di rinforzo, perimetri dal design]
fonti: [9-7Ky6kjXkk, 7aJ4dDyyf20, Lq-SoGgKOcQ]
---
# Orientamento e carichi

Regole trasversali per pezzi FDM che portano carico. Un pezzo stampato non è debole di per sé ma
**anisotropo**: gli strati resistono bene se il carico corre lungo di essi, male se li separa.

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Fonti: [Slant 3D, "10x The Strength of Your 3D Prints"](../fonti/youtube/9-7Ky6kjXkk.md) (link `9-7Ky6kjXkk`); [CNC Kitchen, "Stop Printing Flat: The 45° Secret for Stronger Parts"](../fonti/youtube/7aJ4dDyyf20.md) (link `7aJ4dDyyf20`); [Slant 3D, "3x Part Strength Without Slicer Settings"](../fonti/youtube/Lq-SoGgKOcQ.md) (link `Lq-SoGgKOcQ`).

| # | Regola | Fonte |
|---|---|---|
| O1 | Orienta il pezzo in modo che il carico principale corra **parallelo agli strati**, mai tale da separarli | [P] [1:04](https://youtu.be/9-7Ky6kjXkk?t=64); [1:53](https://youtu.be/7aJ4dDyyf20?t=113), [5:42](https://youtu.be/7aJ4dDyyf20?t=342) |
| O2 | Dopo aver scelto l'orientamento, ricontrolla ogni feature. Un foro con l'asse **parallelo agli strati** si spacca sotto la vite; con l'asse **perpendicolare** lo circondano perimetri circolari ed è robusto | [P] [1:21](https://youtu.be/9-7Ky6kjXkk?t=81), [5:14](https://youtu.be/9-7Ky6kjXkk?t=314); viti a testa svasata [6:05](https://youtu.be/7aJ4dDyyf20?t=365) |
| O3 | Se due feature richiedono orientamenti opposti, orienta per la più critica. Poi rimodella l'altra perché regga anche con gli strati sfavorevoli, con sezioni piene e larghe | [P] [5:14](https://youtu.be/9-7Ky6kjXkk?t=314), [6:06](https://youtu.be/9-7Ky6kjXkk?t=366) e [D] la regola generale; conflitto inevitabile nelle squadrette ad angolo [P] [6:37](https://youtu.be/7aJ4dDyyf20?t=397). Alternativa: O12 |
| O4 | **Sezioni piene e larghe** battono le lame sottili. Le pareti esterne lavorano come le ali di una trave a I e l'infill come l'anima, quindi allontana le pareti dal centro | [P] [6:39](https://youtu.be/9-7Ky6kjXkk?t=399), [6:50](https://youtu.be/9-7Ky6kjXkk?t=410); in flessione il materiale serve dove la trave si allunga e si comprime [0:37](https://youtu.be/Lq-SoGgKOcQ?t=37) |
| O5 | Fai convergere il carico in **un punto noto**, con smussi o una cresta. Un carico su uno spigolo torce il pezzo e strappa gli strati | [P] [6:29](https://youtu.be/9-7Ky6kjXkk?t=389) |
| O6 | Ogni foro, intaglio o spigolo vivo concentra gli sforzi: tienilo solo se ha una funzione | [P] [1:45](https://youtu.be/9-7Ky6kjXkk?t=105) |
| O7 | Metti le feature funzionali, come i fori delle viti, dentro le zone già robuste: le pareti del foro rinforzano il pezzo | [P] [7:50](https://youtu.be/9-7Ky6kjXkk?t=470) |
| O8 | Alla fine togli il materiale che non porta carico | [P] [7:39](https://youtu.be/9-7Ky6kjXkk?t=459) |
| O9 | Rinforzi e nervature devono poggiare sul piatto, senza supporti. Evita fessure e vuoti chiusi nei rinforzi: causano deformazioni e difetti | [P] [4:36](https://youtu.be/9-7Ky6kjXkk?t=276), [4:44](https://youtu.be/9-7Ky6kjXkk?t=284) |
| O10 | Rinforzo locale senza aumentare l'infill: incidi fessure sottili, di circa `h` (da verificare con lo slicer), che lo slicer circonda di perimetri. Inclinale, mai parallele agli strati; nel video sono anche disposte a raggiera | [P] [2:34](https://youtu.be/9-7Ky6kjXkk?t=154), [3:09](https://youtu.be/9-7Ky6kjXkk?t=189), [2:22](https://youtu.be/Lq-SoGgKOcQ?t=142); raggiera [V] [2:48](https://youtu.be/9-7Ky6kjXkk?t=168). Variante per pareti esterne: O21–O22 |
| O11 | Spigoli a lama: dove due facce si incontrano sotto i 45°, il bordo si assottiglia fino a zero. Lascia un piatto di almeno `2·w` o smussa | [C] [gancio a parete](../schede/gancio-a-parete.md), 2026-12-05 |
| O12 | Se nessun orientamento piatto o in piedi va bene (un lato del pezzo resta sempre con gli strati che si separano), **inclina il pezzo di almeno 45°** rispetto alla direzione debole: la resistenza si bilancia, il lato debole guadagna e i lati forti perdono poco | [P] [8:38](https://youtu.be/7aJ4dDyyf20?t=518), [8:48](https://youtu.be/7aJ4dDyyf20?t=528); dati in [M1](#dati-misurati) |
| O13 | Piccole inclinazioni rispetto alla direzione debole non servono: la resistenza segue una curva a S, cala poco vicino all'orientamento ideale e crolla oltre una certa inclinazione | [P] [8:11](https://youtu.be/7aJ4dDyyf20?t=491) |
| O14 | Inclinare serve anche a non allineare i piani tra gli strati con le **concentrazioni di sforzo** (nel video, gli innesti dove un altro pezzo carica il raccordo) | [P] [13:44](https://youtu.be/7aJ4dDyyf20?t=824) |
| O15 | L'inclinazione non è una soluzione sicura: può spostare la rottura altrove (un pezzo inclinato si è spaccato a 45° al montaggio perché troppo stretto; un gancio inclinato non ha retto più di quello in piedi) e far arricciare gli sbalzi. Verifica il pezzo nel suo carico reale | [P] [14:53](https://youtu.be/7aJ4dDyyf20?t=893), [15:03](https://youtu.be/7aJ4dDyyf20?t=903), [15:17](https://youtu.be/7aJ4dDyyf20?t=917) |
| O16 | Pezzo inclinato con appoggio troppo piccolo (uno spigolo, una punta): nello slicer, dopo averlo ruotato, taglia via un piccolo tratto di spigolo o di angolo per creare una base piana, e stampa con brim. Se è un pezzo tuo, progetta direttamente la faccia d'appoggio [D] | [P] [9:11](https://youtu.be/7aJ4dDyyf20?t=551) |
| O17 | Supporti sotto un pezzo inclinato: il pezzo tende ad arricciarsi anche in PLA; i supporti normali, attaccati debolmente, cedono di colpo, il pezzo si solleva e l'ugello lo urta. Usa supporti progettati, collegati rigidamente in pochi punti, oppure riduci la distanza supporto–oggetto (XYZ) accettando supporti più difficili da togliere | [P] [9:33](https://youtu.be/7aJ4dDyyf20?t=573), [10:03](https://youtu.be/7aJ4dDyyf20?t=603), [10:19](https://youtu.be/7aJ4dDyyf20?t=619) |
| O18 | Stampare un pezzo sul fianco per avere gli strati lungo il carico può far sollevare le estremità con i materiali che tendono a deformarsi (warping) | [P] [5:55](https://youtu.be/7aJ4dDyyf20?t=355) |
| O19 | Alternativa all'inclinazione quando servirebbero supporti: dividi il pezzo in due metà stampate piatte, unite da un ponticello sottile, e ripiegalo dopo la stampa (sistema Multiboard) | [P] [15:55](https://youtu.be/7aJ4dDyyf20?t=955); forma [V] [15:50](https://youtu.be/7aJ4dDyyf20?t=950) |
| O20 | Decidi l'orientamento dal primo schizzo: come è caricato il pezzo, se la geometria può evitare i supporti, quali superfici devono essere precise o pulite. L'orientamento automatico dello slicer cerca appoggio e pochi supporti, non la resistenza. Se condividi il modello, esporta lo STL già orientato come va stampato | [P] [0:54](https://youtu.be/7aJ4dDyyf20?t=54), [14:21](https://youtu.be/7aJ4dDyyf20?t=861), [14:33](https://youtu.be/7aJ4dDyyf20?t=873) |
| O21 | **Pareti spesse dal design, non dallo slicer.** Aumentare i perimetri nello slicer funziona, ma la resistenza dipende allora da un'impostazione che si perde quando il file passa a un altro produttore o a un'altra stampante. Ottieni lo stesso effetto nel modello: una corona di feature sottilissime lungo la superficie esterna (fori, ondulazioni, frecce o fessure) fa sì che lo slicer riempia quella zona di perimetri invece che di infill. Utile anche dove non si potrebbe controllare lo spessore di parete, come un'asta stampata in piedi; nel video le fessure sottili lungo il bordo (*ribs*) sono risultate le migliori (M3). Alternativa più pesante: pezzo pieno al 100% | [P] [0:53](https://youtu.be/Lq-SoGgKOcQ?t=53), [1:26](https://youtu.be/Lq-SoGgKOcQ?t=86), [1:33](https://youtu.be/Lq-SoGgKOcQ?t=93), [2:06](https://youtu.be/Lq-SoGgKOcQ?t=126), [2:53](https://youtu.be/Lq-SoGgKOcQ?t=173), [3:41](https://youtu.be/Lq-SoGgKOcQ?t=221); forme [V] [2:10](https://youtu.be/Lq-SoGgKOcQ?t=130), [2:22](https://youtu.be/Lq-SoGgKOcQ?t=142) |
| O22 | Le feature di O21 devono essere **larghe circa 0.2 mm** (circa `h` [D], da verificare nell'anteprima dello slicer): abbastanza per essere viste dallo slicer, abbastanza poco perché le pareti che le circondano si fondano in un blocco unico. Se le pareti restano separate (es. un'ondulazione continua troppo larga) si crea una guaina staccata attorno a un nucleo, e il pezzo diventa più debole | [P] [2:22](https://youtu.be/Lq-SoGgKOcQ?t=142), [2:40](https://youtu.be/Lq-SoGgKOcQ?t=160) |

## Effetti dell'inclinazione sulla superficie

| # | Regola | Fonte |
|---|---|---|
| S1 | Su un pezzo inclinato tutte le facce sono fatte da perimetri e hanno lo stesso aspetto (si perde però la faccia lucida a contatto col piatto) | [P] [10:43](https://youtu.be/7aJ4dDyyf20?t=643) |
| S2 | Superfici organiche o in rilievo con pendenze dolci: ruotale (anche di 90°, sul fianco) finché ogni pendenza, vista come sbalzo, resta entro circa 45°. Spariscono gli scalini degli strati; oltre quel limite i perimetri stampano nel vuoto o si vede l'infill | [P] [10:59](https://youtu.be/7aJ4dDyyf20?t=659), [11:24](https://youtu.be/7aJ4dDyyf20?t=684) |
| S3 | **Linee di ritiro** (shrink lines): quando pareti sottili, stampate separate, vengono unite in un solo strato da un tetto o un ponte pieno, il ritiro le tira verso l'interno e lo strato successivo si sposta, lasciando una tacca. Inclinando il pezzo anche di poco il tetto si stampa un po' per strato e la tacca quasi sparisce | [P] [11:53](https://youtu.be/7aJ4dDyyf20?t=713), [12:22](https://youtu.be/7aJ4dDyyf20?t=742) |

## Dati misurati

| # | Dato | Condizioni della prova | Fonte |
|---|---|---|---|
| M1 | Resistenza a trazione per inclinazione della provetta rispetto al piatto: 0° (piatta) 63 MPa; 30° 44 MPa; 45° 40 MPa (+27% rispetto a in piedi); 60° 36 MPa; 90° (in piedi) 31 MPa, cioè circa metà della piatta | PLA, strato 0.2 mm, stampanti Prusa (Core One per la serie piatta/in piedi); provette di trazione stampate senza supporti, tre a 45° | [M] [2:38](https://youtu.be/7aJ4dDyyf20?t=158), [7:37](https://youtu.be/7aJ4dDyyf20?t=457), [7:50](https://youtu.be/7aJ4dDyyf20?t=470) |
| M2 | L'adesione tra strati vale in genere circa il 50% della resistenza nel piano; dipende da materiale, stampante e impostazioni e crolla, per esempio, con ABS molto raffreddato. Rapporto Z/XY nel grafico: PP ~95%, PCTG ~75%, PC ~68%, PC blend ~63%, PLA ~58%, HIPS ~48%, ABS ~41%, PETG ~39%, ASA ~38% | Prove CNC Kitchen su più materiali (grafico riassuntivo, condizioni non dette nel video) | [P] [5:27](https://youtu.be/7aJ4dDyyf20?t=327), [5:32](https://youtu.be/7aJ4dDyyf20?t=332); valori [V] [5:36](https://youtu.be/7aJ4dDyyf20?t=336) |
| M3 | Cilindro con infill semplice e parete di 1 mm: circa **un terzo** della resistenza dello stesso cilindro con fessure sottili lungo il bordo (O21), che però usa più materiale. Le fessure sono risultate le migliori tra fori, ondulazioni e frecce | Prova Slant 3D su cilindri stampati in piedi [V]; materiale, tipo di carico e impostazioni non detti nel video (dettagli rimandati a un video del canale Tangible Testing) | [M] [2:53](https://youtu.be/Lq-SoGgKOcQ?t=173), [3:00](https://youtu.be/Lq-SoGgKOcQ?t=180); provette [V] [2:05](https://youtu.be/Lq-SoGgKOcQ?t=125) |

Motivo della debolezza tra strati: il nuovo strato fonde solo in parte su quello sotto, e le catene polimeriche restano orientate nel piano di stampa [P] [2:53](https://youtu.be/7aJ4dDyyf20?t=173).

## Divergenze tra fonti

- **Conflitto di orientamento tra due feature (O3 vs O12).** Slant 3D orienta per la feature più
  critica e rimodella l'altra con sezioni piene; CNC Kitchen propone, in alternativa, di inclinare
  il pezzo di almeno 45° per bilanciare la resistenza, avvertendo che non sempre aiuta (O15). Non si
  contraddicono: [D] prima prova a rimodellare (non costa supporti né tempo di stampa), poi valuta
  l'inclinazione se il lato debole resta critico.

