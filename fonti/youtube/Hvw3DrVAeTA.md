# (How) I finally got rid of these blobs!

- **Canale:** CNC Kitchen
- **Link:** https://youtu.be/Hvw3DrVAeTA
- **Durata:** 7:46
- **Pubblicato:** 2020-01-18
- **Studiato il:** 2026-12-20
- **CAD nel video:** nessuna schermata CAD; schermate di Cura (impostazioni Mesh Fixes, tooltip, profili Ultimaker), anteprima del G-code e istogrammi della lunghezza dei movimenti
- **Contributi:** [difetti-di-stampa](../../schede/difetti-di-stampa.md) (blob da segmenti troppo corti, risoluzione e deviazione in Cura, dato sugli istogrammi del G-code)

## Struttura

Video breve senza capitoli, letto per intero. Il problema (blob sparsi su un vaso e sul carlino "Buddy" stampati con l'Alfawise U30 Pro) e la causa 0:05–2:40; l'impostazione di risoluzione di Cura 2:45–4:30; l'analisi del G-code con istogrammi 4:30–6:00; risultato e avvertenze 6:00–7:00; saluti dopo.

| Tratto | Contenuto |
|---|---|
| [0:05](https://youtu.be/Hvw3DrVAeTA?t=5) | Blob sparsi anche in vase mode su una stampante economica Bowden; l'Ender 3 stampa lo stesso G-code senza difetti |
| [1:01](https://youtu.be/Hvw3DrVAeTA?t=61) | Blob a fine perimetro (pressione residua) contro blob da testina che scatta; ogni faccetta diventa un movimento lineare, la scheda non tiene il passo |
| [2:55](https://youtu.be/Hvw3DrVAeTA?t=175) | Cura Mesh Fixes: Maximum Resolution (lunghezza minima dei segmenti) e Maximum Deviation (errore ammesso); schema a 3:30–3:45 |
| [3:47](https://youtu.be/Hvw3DrVAeTA?t=227) | Profili Cura generici a 0,05 mm; 1200 comandi/s a 60 mm/s; Ultimaker 3 a 0,5 mm |
| [4:21](https://youtu.be/Hvw3DrVAeTA?t=261) | Istogrammi della lunghezza dei movimenti: picco 0,16 mm → 0,5 mm, picco di wipe a 0,4 mm |
| [5:59](https://youtu.be/Hvw3DrVAeTA?t=359) | Stampa: movimenti fluidi, blob spariti; non esagerare con la deviazione; provare se i movimenti non sono fluidi |

## Note

- A schermo (4:20–4:25) il profilo Ultimaker 3 ha Maximum Resolution 0,5, Maximum Travel Resolution 0,7, Maximum Deviation 0,05; l'Ultimaker 5S 1,1333 / 0,7 / 0,075. Il parlato dice "Ultimaker 5S fino a 0,7 mm": probabilmente legge la travel resolution; nella scheda si scrive solo "ancora di più".
- Prove su Alfawise U30 Pro (Bowden), firmware che secondo la fonte "fa le bizze": il problema è più evidente lì. Video del 2020: Cura di allora.
- Un solo studio di caso, nessuna misura della qualità oltre all'osservazione dei blob.
