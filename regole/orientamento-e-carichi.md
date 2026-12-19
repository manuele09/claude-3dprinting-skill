# Orientamento e carichi

Regole trasversali per pezzi FDM che portano carico. Un pezzo stampato non è debole di per sé ma
**anisotropo**: gli strati resistono bene se il carico corre lungo di essi, male se li separa.

Fonte di ogni regola: **[P]** parlato, **[V]** visto, **[D]** dedotto, **[E]** esperienza nostra.

| # | Regola | Fonti |
|---|---|---|
| O1 | Orienta il pezzo in modo che il carico principale corra **parallelo agli strati**, mai tale da separarli | [P] [Slant 3D 9-7Ky6kjXkk](../fonti/youtube/9-7Ky6kjXkk.md) 1:02 |
| O2 | Dopo aver scelto l'orientamento, ricontrolla ogni feature. Un foro con l'asse **parallelo agli strati** si spacca sotto la vite; con l'asse **perpendicolare** lo circondano perimetri circolari ed è robusto | [P] 9-7Ky6kjXkk 1:02, 5:08 |
| O3 | Se due feature richiedono orientamenti opposti, orienta per la più critica. Poi rimodella l'altra perché regga anche con gli strati sfavorevoli, con sezioni piene e larghe | [P][D] 9-7Ky6kjXkk 5:08–6:43 |
| O4 | **Sezioni piene e larghe** battono le lame sottili. Le pareti esterne lavorano come le ali di una trave a I e l'infill come l'anima, quindi allontana le pareti dal centro | [P] 9-7Ky6kjXkk 6:43 |
| O5 | Fai convergere il carico in **un punto noto**, con smussi o una cresta. Un carico su uno spigolo torce il pezzo e strappa gli strati | [P] 9-7Ky6kjXkk 6:10 |
| O6 | Ogni foro, intaglio o spigolo vivo concentra gli sforzi: tienilo solo se ha una funzione | [P] 9-7Ky6kjXkk 1:39 |
| O7 | Metti le feature funzionali, come i fori delle viti, dentro le zone già robuste | [P] 9-7Ky6kjXkk 7:19 |
| O8 | Alla fine togli il materiale che non porta carico | [P] 9-7Ky6kjXkk 7:19 |
| O9 | Rinforzi e nervature devono poggiare sul piatto, senza supporti. Evita i vuoti chiusi nei rinforzi | [P] 9-7Ky6kjXkk 3:58 |
| O10 | Rinforzo locale senza aumentare l'infill: incidi fessure sottili, di circa `h` (da verificare con lo slicer), che lo slicer circonda di perimetri. Inclinale o disponile a raggiera, mai parallele agli strati | [P][V] 9-7Ky6kjXkk 2:31–3:58 |
| O11 | Spigoli a lama: dove due facce si incontrano sotto i 45°, il bordo si assottiglia fino a zero. Lascia un piatto di almeno `2·w` o smussa | [E] gancio 2026-12-05 |
