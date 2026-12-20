# How to 3D Print Warp-Free on any Printer! Peel-off Layer Trick.

- **Canale:** JanTec Engineering
- **Link:** https://youtu.be/gbtlL8mTqJI
- **Durata:** 14:16
- **Pubblicato:** 2024-10-30
- **Studiato il:** 2026-12-20
- **CAD nel video:** nessuna modellazione; schermate di PrusaSlicer 2.8 (cursore strati, Cut, custom G-code)
- **Contributi:** [deformazione-e-warping](../../schede/deformazione-e-warping.md) (warping vs adesione, strato base di PLA/PETG sotto ABS/ASA/TPU/PP con esiti per coppia, base staccabile con linguetta per ASA, procedura nello slicer: cambio estrusore, Cut in Z, custom G-code M104/M600/M109, limiti sui pezzi grandi)

## Struttura

Video di prove, non di un pezzo: lo stesso trucco (strato base di un materiale diverso) provato con TPU, ABS, ASA e PP. Conclusioni su ABS a 7:23, procedura nello slicer 7:54–10:30, risultato migliore (base staccabile ASA su PLA) 11:02–12:17.

| Tratto | Contenuto |
|---|---|
| [0:00](https://youtu.be/gbtlL8mTqJI?t=0) Introduction to tricks | Idea: due materiali compatibili, uno aderisce meglio al piano; serve anche per materiali che aderiscono troppo |
| [2:01](https://youtu.be/gbtlL8mTqJI?t=121) TPU adhesion experiments | TPU su 2 strati di PLA o PETG: adesione ottima, base non staccabile; utile se il fondo non deve essere elastico |
| [3:38](https://youtu.be/gbtlL8mTqJI?t=218) Workspace upgrade | Sponsor (scrivania), nessun contenuto tecnico |
| [5:17](https://youtu.be/gbtlL8mTqJI?t=317) ABS on PLA warping tests | Warping vs adesione; ABS su PLA bene su pezzi piccoli, non basta su pezzi grandi e larghi; base non staccabile |
| [7:54](https://youtu.be/gbtlL8mTqJI?t=474) Multi-material setup | Cambio estrusore dal cursore strati; taglio in Z (Cut) a n strati × h; stessa temperatura del piano nei due profili |
| [9:15](https://youtu.be/gbtlL8mTqJI?t=555) Manual filament swapping | Custom G-code M104/M600/M109 sul cursore strati; Klipper con macro M600 |
| [10:32](https://youtu.be/gbtlL8mTqJI?t=632) ASA and PLA combination | ASA su 3 strati di PLA a 60 °C senza camera: nessun warping; base con linguetta che si stacca; 5 strati pieni di fondo |
| [12:17](https://youtu.be/gbtlL8mTqJI?t=737) Printing polypropylene | PP su PLA non attacca; PP su PETG solo pezzi piccoli; idea PETG come supporto per PP |

## Note

- Numeri detti: ritiro ABS ~1%; base di 2 strati a 0,2 mm (ABS, TPU) e 3 strati (ASA); piano a 60 °C in entrambi i profili; nel G-code l'esempio di 250 °C per ABS (del caso d'esempio, non riportato in scheda).
- Prove qualitative, nessuna misura del warping. Video sponsorizzato (FlexiSpot).
- Cita il video precedente del canale sulle combinazioni di materiali (KnvEhYCimKc, già candidato) e un'idea di HRI (Electroplating 3D Prints) per la base staccabile (id non indicato).

## Altri argomenti

- materiali: [1:15](https://youtu.be/gbtlL8mTqJI?t=75)–1:45 e [12:17](https://youtu.be/gbtlL8mTqJI?t=737)–13:30, compatibilità tra coppie di materiali (TPU-PLA/PETG, ABS-PLA, ASA-PLA, PP-PETG), PP sui piani standard.
- supporti-progettati: [13:08](https://youtu.be/gbtlL8mTqJI?t=788)–13:35, PETG come materiale di supporto per PP, come il PLA per il PETG (solo idea, non provata).
