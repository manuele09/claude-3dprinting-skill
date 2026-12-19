---
tema: Orientamento e carichi
sinonimi: [anisotropia, strati, layer, fori e viti, sezioni piene, concentrazione degli sforzi, nervature, micro-feature, spigoli a lama]
fonti: [9-7Ky6kjXkk]
---
# Orientamento e carichi

Regole trasversali per pezzi FDM che portano carico. Un pezzo stampato non è debole di per sé ma
**anisotropo**: gli strati resistono bene se il carico corre lungo di essi, male se li separa.

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Tutti i minuti sono del video [Slant 3D, "10x The Strength of Your 3D Prints"](../fonti/youtube/9-7Ky6kjXkk.md).

| # | Regola | Fonte |
|---|---|---|
| O1 | Orienta il pezzo in modo che il carico principale corra **parallelo agli strati**, mai tale da separarli | [P] [1:04](https://youtu.be/9-7Ky6kjXkk?t=64) |
| O2 | Dopo aver scelto l'orientamento, ricontrolla ogni feature. Un foro con l'asse **parallelo agli strati** si spacca sotto la vite; con l'asse **perpendicolare** lo circondano perimetri circolari ed è robusto | [P] [1:21](https://youtu.be/9-7Ky6kjXkk?t=81), [5:14](https://youtu.be/9-7Ky6kjXkk?t=314) |
| O3 | Se due feature richiedono orientamenti opposti, orienta per la più critica. Poi rimodella l'altra perché regga anche con gli strati sfavorevoli, con sezioni piene e larghe | [P] [5:14](https://youtu.be/9-7Ky6kjXkk?t=314), [6:06](https://youtu.be/9-7Ky6kjXkk?t=366) e [D] la regola generale |
| O4 | **Sezioni piene e larghe** battono le lame sottili. Le pareti esterne lavorano come le ali di una trave a I e l'infill come l'anima, quindi allontana le pareti dal centro | [P] [6:39](https://youtu.be/9-7Ky6kjXkk?t=399), [6:50](https://youtu.be/9-7Ky6kjXkk?t=410) |
| O5 | Fai convergere il carico in **un punto noto**, con smussi o una cresta. Un carico su uno spigolo torce il pezzo e strappa gli strati | [P] [6:29](https://youtu.be/9-7Ky6kjXkk?t=389) |
| O6 | Ogni foro, intaglio o spigolo vivo concentra gli sforzi: tienilo solo se ha una funzione | [P] [1:45](https://youtu.be/9-7Ky6kjXkk?t=105) |
| O7 | Metti le feature funzionali, come i fori delle viti, dentro le zone già robuste: le pareti del foro rinforzano il pezzo | [P] [7:50](https://youtu.be/9-7Ky6kjXkk?t=470) |
| O8 | Alla fine togli il materiale che non porta carico | [P] [7:39](https://youtu.be/9-7Ky6kjXkk?t=459) |
| O9 | Rinforzi e nervature devono poggiare sul piatto, senza supporti. Evita fessure e vuoti chiusi nei rinforzi: causano deformazioni e difetti | [P] [4:36](https://youtu.be/9-7Ky6kjXkk?t=276), [4:44](https://youtu.be/9-7Ky6kjXkk?t=284) |
| O10 | Rinforzo locale senza aumentare l'infill: incidi fessure sottili, di circa `h` (da verificare con lo slicer), che lo slicer circonda di perimetri. Inclinale, mai parallele agli strati; nel video sono anche disposte a raggiera | [P] [2:34](https://youtu.be/9-7Ky6kjXkk?t=154), [3:09](https://youtu.be/9-7Ky6kjXkk?t=189); raggiera [V] [2:48](https://youtu.be/9-7Ky6kjXkk?t=168) |
| O11 | Spigoli a lama: dove due facce si incontrano sotto i 45°, il bordo si assottiglia fino a zero. Lascia un piatto di almeno `2·w` o smussa | [C] [gancio a parete](../schede/gancio-a-parete.md), 2026-12-05 |
