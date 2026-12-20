# How to get the Perfect First Layer - 3DP101

- **Canale:** Maker's Muse
- **Link:** https://youtu.be/Fo42S22BTwg
- **Durata:** 7:03
- **Pubblicato:** 2016-10-30
- **Studiato il:** 2026-12-20
- **CAD nel video:** nessuno; schermate di Simplify3D (scheda Layer, Cooling, Additions)
- **Contributi:** [calibrazione](../../schede/calibrazione.md) (primo strato: impostazioni, skirt/brim/raft, procedura); [deformazione-e-warping](../../schede/deformazione-e-warping.md) (brim contro il warping)

## Struttura

Video di impostazioni, non di un pezzo: prova su un disco sottile con logo (un solo profilo di stampante, Wanhao i3 v2, letto manuale), prima con le impostazioni del primo strato al 100% e poi corrette. Il risultato finale è a 5:01–5:30.

| Tratto | Contenuto |
|---|---|
| [0:00](https://youtu.be/Fo42S22BTwg?t=0) Introduction to first layers | Presuppone piatto livellato e altezza ugello corretta; stampa piatta e larga per verificarlo |
| [1:04](https://youtu.be/Fo42S22BTwg?t=64) Slicer settings overview | Fattori: velocità, impostazioni del primo strato, skirt/brim/raft; prova senza correzioni: l'ugello non estrude subito e strappa il filo |
| [2:13](https://youtu.be/Fo42S22BTwg?t=133) Adjusting layer parameters | Primo strato: velocità 50%, altezza 90%, larghezza estrusione aumentabile |
| [2:55](https://youtu.be/Fo42S22BTwg?t=175) Managing cooling fan speeds | Ventola spenta sul primo strato, accesa dal secondo |
| [3:30](https://youtu.be/Fo42S22BTwg?t=210) Using skirts and brims | Skirt per innescare l'estrusore; brim (skirt a distanza 0, ≥4 giri) per adesione, warping, pezzi alti |
| [4:26](https://youtu.be/Fo42S22BTwg?t=266) Implementation of rafts | Raft: perdona il livellamento, utile per pezzi delicati o con molti supporti; costa tempo e materiale |
| [5:01](https://youtu.be/Fo42S22BTwg?t=301) Final results and conclusion | Risultato senza vuoti; leggera sovrapposizione accettata; finitura del fondo secondo il piano |

## Note

- Numeri detti: velocità primo strato 50%, altezza primo strato 90%, larghezza 100% (non cambiata), skirt a distanza 0 con 4 o più giri. Valori relativi di Simplify3D, che esprime il primo strato in % di quello normale.
- Video sponsorizzato da Simplify3D; i nomi dei parametri negli slicer attuali sono una corrispondenza nostra [D].
- Rimanda a un video sul livellamento del piano (id non indicato) e al test "Square and circle" di cbruner su Thingiverse.

## Altri argomenti

- deformazione-e-warping: [4:01](https://youtu.be/Fo42S22BTwg?t=241)–4:20, brim (skirt attaccato al pezzo, ≥4 giri) contro warping e pezzi alti che si ribaltano.
- qualita-superficiale: [5:40](https://youtu.be/Fo42S22BTwg?t=340)–6:05, la finitura del fondo dipende dal piano (vetro/PEI-like lucido, BuildTak opaco); il raft lascia il fondo più ruvido.
