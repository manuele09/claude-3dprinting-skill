# 3D Print parts TWICE as fast with simple slicer tweaks. 3DP101

- **Canale:** Maker's Muse
- **Link:** https://youtu.be/3kW9SnK4LKc
- **Durata:** 14:41
- **Pubblicato:** 2018-12-13
- **Studiato il:** 2026-12-20
- **CAD nel video:** nessuna schermata CAD; schermate di PrusaSlicer 1.41 (impostazioni di stampa, anteprima, stime di tempo e materiale)
- **Contributi:** [costo-e-velocita](../../schede/costo-e-velocita.md) (profilo bozza: strato, gusci, riempimento, velocità, temperatura; limiti della velocità)

## Struttura

Video su un profilo "bozza" (0.3mm stupid fast) per Prusa MK3 con ugello 0,4 e PLA. Il profilo finale è mostrato da 6:27 a 11:44 (impostazioni di stampa e del filamento), il confronto con il profilo di fabbrica 0,15 mm da 11:44 a 13:14. Prima: motivi e limiti della velocità; dopo: conclusioni. Niente sponsor.

| Tratto | Contenuto |
|---|---|
| [0:00](https://youtu.be/3kW9SnK4LKc?t=0) Introduction to fast printing | Pezzo grande a piatto pieno; tempo e materiale crescono con il volume (scala 200% → ~8×) |
| [1:11](https://youtu.be/3kW9SnK4LKc?t=71) Limitations of speed | Tre limiti: fusione, raffreddamento, rigidezza del telaio (ghosting) |
| [2:54](https://youtu.be/3kW9SnK4LKc?t=174) Strategy for reliable speed | Profilo prudente e affidabile; il compromesso è altezza strato e riempimento: 0,15→0,3 mm dimezza il tempo |
| [4:06](https://youtu.be/3kW9SnK4LKc?t=246) Slicer settings for fast printing | Anteprima: strato 0,3 (compromesso con ugello 0,4), pochi perimetri e riempimento |
| [5:55](https://youtu.be/3kW9SnK4LKc?t=355) Testing print strength | Il pezzo bozza non si spezza a mano |
| [6:27](https://youtu.be/3kW9SnK4LKc?t=387) Detailed slicer configuration | Primo strato 0,2, 2 perimetri, 3+3 strati pieni, 10% cubico, niente supporti né raft, velocità alzate, travel e accelerazioni predefiniti |
| [10:02](https://youtu.be/3kW9SnK4LKc?t=602) Filament temperature and time | PLA a 210 °C per reggere la velocità e migliorare l'adesione tra strati; stima 11 h, confermata |
| [11:44](https://youtu.be/3kW9SnK4LKc?t=704) Comparison with optimal settings | Profilo fabbrica 0,15 mm, 20%, 7+5 strati pieni, velocità circa metà: 1 g 3 h 41 min |
| [13:14](https://youtu.be/3kW9SnK4LKc?t=794) Conclusion and takeaways | Qualità peggiore sulle superfici superiori; per pezzi finali più riempimento e perimetri; dipende dalla macchina |

## Note

- Numeri visti nello slicer (fotogrammi 9:05, 11:28, 12:20, 13:08): velocità bozza 100/50/70/250/250/100, ponti 60, gap fill 80, travel 170, primo strato 30 mm/s; profilo fine 45/25/35/200/200/50, ponti 30, gap fill 40, travel 180; accelerazioni perimetri 800 in entrambi. Stime: bozza 10 h 52 min, 245 g; fine 1 g 3 h 41 min, 311 g. Riportati nella scheda come confronto tra profili, non sono quote di un pezzo.
- Video del 2018 (PrusaSlicer 1.41.1 beta, Prusa MK3): valori assoluti di velocità superati dalle stampanti attuali.
- Cita altri video del canale (ghosting, altezza strato e ugello, progettare senza supporti) senza link con id: non registrati.
- La trascrizione automatica scrive "precious/Purusha slicer" per PrusaSlicer, "shelves" per shells.

## Altri argomenti

- pareti-e-riempimento: [7:19](https://youtu.be/3kW9SnK4LKc?t=439)–8:05, riempimento cubico al 10% per bozze, "3D" e resistente in tutte le direzioni secondo l'autore (parere non misurato); [6:51](https://youtu.be/3kW9SnK4LKc?t=411)–7:15, 2 perimetri e 3 strati pieni sopra/sotto, riempimento visibile sotto superfici ampie.
- supporti-progettati: [8:20](https://youtu.be/3kW9SnK4LKc?t=500)–8:50, progettare senza supporti o con supporti disegnati nel modello; ponti al posto dei supporti.
- qualita-superficiale: [2:34](https://youtu.be/3kW9SnK4LKc?t=154)–2:54 e [9:55](https://youtu.be/3kW9SnK4LKc?t=595), rigidezza del telaio e accelerazioni alte causano ghosting.
- materiali: [10:20](https://youtu.be/3kW9SnK4LKc?t=620)–11:30, PLA più caldo (210 °C) per stampa veloce: adesione tra strati migliore, finitura peggiore, supporti che si staccano peggio.
