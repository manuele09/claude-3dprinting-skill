# Cut print times in HALF with these simple slicer changes!

- **Canale:** Maker's Muse
- **Link:** https://youtu.be/5aKl9MYshqY
- **Durata:** 13:20
- **Pubblicato:** 2025-05-30
- **Studiato il:** 2026-12-20
- **CAD nel video:** nessuna schermata CAD; Bambu Studio (impostazioni del filamento, anteprima con stime di tempo e materiale)
- **Contributi:** [costo-e-velocita](../../schede/costo-e-velocita.md) (flusso volumetrico come primo limite, support cubic/lightning/zero riempimento, sequenza per oggetto, supporti dipinti, multicolore e torre di spurgo, routine di avvio, preriscaldamento; divergenze su altezza strato e superficie sul piano); [deformazione-e-warping](../../schede/deformazione-e-warping.md) (preriscaldare la camera per ABS)

## Struttura

Elenco di consigli per accorciare le stampe su stampanti veloci moderne (Bambu, Sovol), aggiornamento del video del 2018 [3kW9SnK4LKc](3kW9SnK4LKc.md). Non c'è un profilo unico: ogni capitolo è una leva, con confronti di stime nello slicer. Sponsor: solo l'ebook dell'autore in chiusura (12:51).

| Tratto | Contenuto |
|---|---|
| [0:00](https://youtu.be/5aKl9MYshqY?t=0) Introduction to fast printing | Stampanti a 200+ mm/s; si può ancora dimezzare il tempo |
| [0:39](https://youtu.be/5aKl9MYshqY?t=39) Maximizing volumetric speed | L'altezza strato non è più la leva principale; il limite è il flusso volumetrico; valori di fabbrica prudenti (più bassi nei profili generici); torre a gradini per trovarlo |
| [3:29](https://youtu.be/5aKl9MYshqY?t=209) Optimizing infill settings | Densità di fabbrica troppo alte; support cubic 10–15%; lightning senza resistenza; nessun riempimento con sbalzi dolci + un perimetro in più |
| [5:48](https://youtu.be/5aKl9MYshqY?t=348) Print sequence optimization | Per oggetto: meno travel, un fallimento non si propaga (stima 4 h 59 → 4 h 43) |
| [6:55](https://youtu.be/5aKl9MYshqY?t=415) Orientation and support | Orientamento per linee lunghe e senza supporti; più superficie sul piano; supporti dipinti a mano; confronto normali/albero/snug |
| [9:11](https://youtu.be/5aKl9MYshqY?t=551) Efficient multicolor printing | Multicolore 3 h → 33 h; cambio colore ad altezza; torre di spurgo disattivabile tranne scuro→chiaro |
| [10:41](https://youtu.be/5aKl9MYshqY?t=641) Workflow improvements | Disattivare routine di avvio e timelapse; filamento giusto già caricato; preriscaldare mentre si fa lo slicing (camera calda per ABS) |
| [13:00](https://youtu.be/5aKl9MYshqY?t=780) Conclusion | Ebook dell'autore |

## Note

- Numeri visti nello slicer: sequenza per strato 4 h 59 min / 55,66 g, travel 41 min; per oggetto 4 h 43 min / 55,54 g, travel 27 min (6:17, con avviso che la differenza varia con i rallentamenti per raffreddamento). Supporti sullo stesso pezzo grande: normali automatici 1041 g / 1 g 2 h 4 min; albero dipinti 560 g / 1 g 2 h 29 min; snug dipinti 969 g / 22 h 52 min (8:57–9:07). Multicolore 3 h contro 33 h 28 min (9:35). Riportati nella scheda come confronti tra impostazioni.
- Nessun valore di flusso volumetrico consigliato: solo il metodo (torre a gradini).
- Non cita altri video con id.

## Altri argomenti

- pareti-e-riempimento: [3:35](https://youtu.be/5aKl9MYshqY?t=215)–5:48, support cubic 10–15%, lightning senza resistenza, zero riempimento con sbalzi interni dolci e un perimetro in più; resistenza soprattutto dai perimetri.
- supporti-progettati: [7:39](https://youtu.be/5aKl9MYshqY?t=459)–9:10, supporti dipinti a mano solo dove la zona nasce nel vuoto, poi ponte; opzione per non supportare i ponti; normali/albero/snug a confronto.
- sbalzi-e-ponti: [5:16](https://youtu.be/5aKl9MYshqY?t=316)–5:40, sbalzi interni dolci e soffitti a ponte senza riempimento; [8:36](https://youtu.be/5aKl9MYshqY?t=516) supporti disattivati sotto i ponti.
- orientamento-e-resistenza: [7:16](https://youtu.be/5aKl9MYshqY?t=436)–7:45, orientamento di stampa diverso da quello d'uso; massima superficie sul piano.
- deformazione-e-warping: [12:33](https://youtu.be/5aKl9MYshqY?t=753)–12:55, preriscaldare la camera per ABS contro il warping.
- qualita-superficiale: [11:01](https://youtu.be/5aKl9MYshqY?t=661)–11:22, il timelapse su stampanti a piatto mobile peggiora la qualità.
