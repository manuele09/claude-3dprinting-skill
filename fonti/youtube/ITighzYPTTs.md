# The Most Misdiagnosed Print Error — Fix ALL Shrink & Wall Lines

- **Canale:** Factorian Designs
- **Link:** https://youtu.be/ITighzYPTTs
- **Durata:** 12:33
- **Pubblicato:** 2025-11-21
- **Studiato il:** 2026-12-20
- **CAD nel video:** Alibre (sponsor): sezioni del coperchio e della scatola di prova con smussi interni, gradino del pavimento abbassato, smusso più raccordo sul bordo esterno; anteprima di OrcaSlicer con i tempi per strato
- **Contributi:** [difetti-di-stampa](../../schede/difetti-di-stampa.md) (linea di ritiro alla quota del pavimento: causa, impostazioni, disaccoppiamento e mascheramento nel modello); [orientamento-e-carichi](../../regole/orientamento-e-carichi.md) (S3 (link di conferma))

## Struttura

Video breve con capitoli, letto per intero. Niente "versione finale" di un pezzo: è un catalogo di rimedi contro la linea di ritiro alla quota del pavimento (box/hull line), provati su un coperchio di prova (PLA, 0,2 mm, 2 pareti, OrcaSlicer) e confrontati su stampe affiancate. Sponsor Alibre a 6:15–6:35 e 9:05–9:25, saltato.

| Tratto | Contenuto |
|---|---|
| [0:00](https://youtu.be/ITighzYPTTs?t=0) Understand why weird wall lines & wall bulges appear on floors of 3D prints | Linea alla quota della superficie interna; strati lenti nella vista "layer times"; uniformare i tempi per strato (modificatori, tempo minimo 150 s) peggiora; causa: la massa dello strato pieno ritira e tira dentro le pareti collegate |
| [3:19](https://youtu.be/ITighzYPTTs?t=199) How to fix the box bulge / hull line with decoupling techniques | Separare pareti e strati pieni: parete più spessa, overlap top/infill a 0 o negativo, linea più stretta con filtro dei piccoli spazi, ordine inner-outer-inner, precise wall, fessura interna, smussi sugli spigoli del pavimento |
| [7:04](https://youtu.be/ITighzYPTTs?t=424) Control shrinkage to improve your 3D prints even more | Ventola al 100 % (PLA), ambiente fresco e camera aperta, velocità uniformi; impostazioni + smusso interno tolgono la linea; sporgenze funzionali piatte spezzate in tratti; altre impostazioni dipendenti dal pezzo; materiali che ritirano meno |
| [10:12](https://youtu.be/ITighzYPTTs?t=612) Can't remove your floor line? Hide artifacts in smart ways! | Nascondere: fuzzy skin, motivo in rilievo sulla parete, pavimento portato sul piano più smusso e raccordo sul bordo inferiore esterno; basi inclinate o curve |

## Note

- Prove di una sola stampante, in PLA; confronti solo visivi (nessuna misura della profondità della linea).
- La fonte cita uno schizzo di un utente per le pareti inclinate (5:59) e un post di Prusa con modificatori per la Benchy (6:45): non individuati.
- Molto probabilmente è il "video precedente" sulla shrink line citato in [gVU5If1VsAM](gVU5If1VsAM.md) a 18:13 (stesso canale, pubblicato prima).

## Altri argomenti

- pareti-e-riempimento: [4:08](https://youtu.be/ITighzYPTTs?t=248)–4:20, overlap top/infill con le pareti (15 % di base; a 0 % il pezzo è molto più debole); [5:06](https://youtu.be/ITighzYPTTs?t=306)–5:35, ordine pareti inner-outer-inner (parete esterna più precisa; con 2 pareti diventa outer-inner e la cucitura si vede di più); [5:45](https://youtu.be/ITighzYPTTs?t=345), precise wall riduce l'overlap della parete esterna.
- materiali: [9:57](https://youtu.be/ITighzYPTTs?t=597)–10:10, tabella qualitativa del ritiro (PLA e TPU bassi, PETG basso-medio, ASA medio, ABS medio-alto, nylon alto, PC molto alto) e caricati con fibra che ritirano meno.
- qualita-superficiale: [10:16](https://youtu.be/ITighzYPTTs?t=616)–10:40, fuzzy skin (conta lo spessore), anche dipinta o con modificatori; [10:42](https://youtu.be/ITighzYPTTs?t=642)–11:05, motivi in rilievo sulla parete per nascondere difetti.
