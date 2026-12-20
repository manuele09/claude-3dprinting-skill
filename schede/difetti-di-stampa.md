---
argomento: Difetti di stampa
sinonimi: [difetti, difetti di stampa, print defects, troubleshooting, blob, blobs, zits, brufoli, grumi sulla superficie, puntini, sbavature, scatti della testina, stuttering, balbettio, pause nel movimento, buffer underrun, segmenti piccoli, tiny segments, risoluzione, maximum resolution, maximum deviation, maximum travel resolution, resolution, G-code resolution, slice resolution, arc fitting, vase mode, spiralize, bowden, coasting, wipe, retrazione, fori nella parete, pinholes, filamento umido, scolorimento, shrink line]
fonti: [Hvw3DrVAeTA, gVU5If1VsAM]
regole: []
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Difetti di stampa

- **Cosa risolve:** difetti visibili sulla superficie o nelle pareti e come risalire alla causa. Per ora: blob ("zits") sparsi anche dove non ci sono retrazioni, dovuti a movimenti troppo corti che la scheda non elabora in tempo; fori nella parete esterna da retrazione eccessiva; scolorimento delle pareti.
- **Slicer:** Cura: *Mesh Fixes* (nelle versioni vecchie *Experimental*) → *Maximum Resolution*, *Maximum Travel Resolution*, *Maximum Deviation* **[P]** [3:12](https://youtu.be/Hvw3DrVAeTA?t=192); **[V]** [3:50](https://youtu.be/Hvw3DrVAeTA?t=230). Secondo la fonte quasi tutti gli slicer hanno un'impostazione di risoluzione, che non funziona sempre allo stesso modo **[P]** [2:55](https://youtu.be/Hvw3DrVAeTA?t=175). Equivalenti probabili, da verificare: OrcaSlicer/Bambu Studio *Resolution* (sezione Precision), PrusaSlicer *Slice resolution* e *G-code resolution*; anche *Arc fitting* riduce il numero di comandi sulle curve **[D]**.
- **Fonti:** [CNC Kitchen, "(How) I finally got rid of these blobs!"](../fonti/youtube/Hvw3DrVAeTA.md): blob da movimenti troppo corti e impostazione di risoluzione di Cura, con l'analisi del G-code, 0:05–6:59 (Cura, 2020).
  Tratti già individuati: [Factorian Designs, calibrazione del filamento](../fonti/youtube/gVU5If1VsAM.md) 15:59–16:12 (fori da retrazione alta), 18:03–18:18 (scolorimento e shrink line).
- **Schede collegate:** [calibrazione del filamento](calibrazione-filamento.md) (retrazione, pressure advance), [deformazione e warping](deformazione-e-warping.md).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## In breve

1. **Blob dove finisce un perimetro:** la pressione accumulata nel sistema di estrusione spinge fuori materiale prima che la retrazione la scarichi; si cura di solito con coasting, wipe o retrazione più alta **[P]** [1:01](https://youtu.be/Hvw3DrVAeTA?t=61), [1:10](https://youtu.be/Hvw3DrVAeTA?t=70). Le impostazioni sono in [calibrazione del filamento](calibrazione-filamento.md).
2. **Blob sparsi anche senza retrazioni** (persino in vase mode, a velocità teoricamente costante): guardare se la testina **scatta** durante la stampa. Se sì, la causa può essere il G-code fatto di tantissimi movimenti corti che la scheda non riesce a leggere ed elaborare in tempo: la macchina rallenta e, con la pressione nel sistema, estrude un po' più largo **[P]** [0:05](https://youtu.be/Hvw3DrVAeTA?t=5), [1:20](https://youtu.be/Hvw3DrVAeTA?t=80), [1:24](https://youtu.be/Hvw3DrVAeTA?t=84), [2:01](https://youtu.be/Hvw3DrVAeTA?t=121), [2:12](https://youtu.be/Hvw3DrVAeTA?t=132).
3. **Rimedio:** alzare la *risoluzione minima* dei segmenti (Cura *Maximum Resolution*) lasciando bassa la *deviazione massima*, così lo slicer fonde i segmenti corti in movimenti più lunghi e fluidi **[P]** [2:59](https://youtu.be/Hvw3DrVAeTA?t=179), [3:24](https://youtu.be/Hvw3DrVAeTA?t=204); nella prova della fonte i blob sono spariti **[P]** [6:19](https://youtu.be/Hvw3DrVAeTA?t=379).
4. **Fori piccoli nella parete esterna** simili a quelli del filamento umido: possono venire da una retrazione troppo alta; tenerla bassa se possibile **[P]** [15:59](https://youtu.be/gVU5If1VsAM?t=959).
5. **Leggero scolorimento delle pareti:** su alcuni filamenti (TPU nella prova) migliora abbassando la ventola **[P]** [18:03](https://youtu.be/gVU5If1VsAM?t=1083).

## Impostazioni

| Parametro | Regola o valore indicativo | Effetto | Compromesso | Fonte |
|---|---|---|---|---|
| Lunghezza minima dei segmenti (Cura *Maximum Resolution*) | i profili generici di Cura (Ender 3 e altri) usano 0,05 mm, troppo poco; il profilo Ultimaker 3 usa 0,5 mm (10 volte tanto), quello Ultimaker 5S ancora di più. Punto di partenza: 0,5 mm | lo slicer fonde i segmenti più corti di questo valore: G-code più piccolo, movimenti più fluidi, la stampante mantiene la velocità | può alterare leggermente le dimensioni del modello; a 0,5 mm la fonte non ha visto peggioramenti di qualità | [P] [3:24](https://youtu.be/Hvw3DrVAeTA?t=204), [3:47](https://youtu.be/Hvw3DrVAeTA?t=227), [4:21](https://youtu.be/Hvw3DrVAeTA?t=261), [6:26](https://youtu.be/Hvw3DrVAeTA?t=386); [V] [4:20](https://youtu.be/Hvw3DrVAeTA?t=260) |
| Deviazione massima (Cura *Maximum Deviation*) | **bassa**: 0,05 mm va bene | errore geometrico massimo ammesso dalla semplificazione: se fondere due segmenti lo supererebbe, Cura tiene anche segmenti più corti della lunghezza minima | alzarla altera le dimensioni: non usare valori alti, soprattutto qui | [P] [3:24](https://youtu.be/Hvw3DrVAeTA?t=204), [3:47](https://youtu.be/Hvw3DrVAeTA?t=227), [6:26](https://youtu.be/Hvw3DrVAeTA?t=386); [V] [3:30](https://youtu.be/Hvw3DrVAeTA?t=210)–3:45 |
| *Maximum Travel Resolution* (Cura) | 0,7 mm nei profili Ultimaker visti a schermo | stessa semplificazione sugli spostamenti a vuoto **[D]** | non commentata nella fonte | [V] [4:20](https://youtu.be/Hvw3DrVAeTA?t=260) |
| Retrazione | bassa, mai zero | — | troppo alta: piccoli fori nella parete esterna | [P] [15:59](https://youtu.be/gVU5If1VsAM?t=959) |
| Ventola | più bassa per i filamenti che scoloriscono | pareti di colore uniforme | — | [P] [18:03](https://youtu.be/gVU5If1VsAM?t=1083) |

Perché la lunghezza minima conta: a 60 mm/s con segmenti da 0,05 mm la scheda dovrebbe elaborare fino a 1200 comandi al secondo, troppi almeno per i vecchi processori a 8 bit **[P]** [4:09](https://youtu.be/Hvw3DrVAeTA?t=249). Lo stesso limite si vede su una fresa CNC con movimenti troppo corti e con OctoPrint che non riesce a inviare i comandi abbastanza in fretta per il riempimento gyroid **[P]** [1:47](https://youtu.be/Hvw3DrVAeTA?t=107), [2:01](https://youtu.be/Hvw3DrVAeTA?t=121). Il problema nasce da modelli molto lisci e fitti: ogni faccetta della mesh diventa un movimento lineare **[P]** [1:47](https://youtu.be/Hvw3DrVAeTA?t=107).

**Dato misurato [M]** (Cura, modello del carlino "Buddy" a faccette fini, ~10000 righe di G-code analizzate): con lunghezza minima 0,05 mm la lunghezza dei movimenti di stampa ha il picco a circa 0,16 mm (più un picco isolato a 0,4 mm, la distanza di wipe); con 0,5 mm il picco si sposta a 0,5 mm, restano alcuni movimenti più corti per il vincolo di deviazione e il file G-code si riduce **[M]** [5:20](https://youtu.be/Hvw3DrVAeTA?t=320), [5:30](https://youtu.be/Hvw3DrVAeTA?t=330), [5:42](https://youtu.be/Hvw3DrVAeTA?t=342), [5:59](https://youtu.be/Hvw3DrVAeTA?t=359). Stampa su Alfawise U30 Pro (Bowden): blob spariti e movimenti fluidi **[P]** [6:19](https://youtu.be/Hvw3DrVAeTA?t=379).

## Procedura (calibrazione o diagnosi)

1. **Dove sono i blob?** Solo dove finisce un perimetro o alla cucitura → pressione residua: coasting, wipe, retrazione, pressure advance ([calibrazione del filamento](calibrazione-filamento.md)) **[P]** [1:10](https://youtu.be/Hvw3DrVAeTA?t=70). Sparsi a caso sulla superficie, anche in vase mode → passo 2.
2. **Guardare la testina mentre stampa** una superficie curva e fine: se procede a scatti, il G-code ha probabilmente segmenti troppo corti; nel G-code non si vedono errori né movimenti all'indietro **[P]** [1:24](https://youtu.be/Hvw3DrVAeTA?t=84).
3. **Prova di confronto:** nella fonte un'altra stampante (Ender 3) stampava lo stesso G-code senza difetti, e il problema era più evidente per il firmware dell'Alfawise **[P]** [2:35](https://youtu.be/Hvw3DrVAeTA?t=155), [6:44](https://youtu.be/Hvw3DrVAeTA?t=404): se un'altra macchina stampa pulito lo stesso file, il limite è nell'elettronica o nel firmware, non nel modello **[D]**.
4. **Rifare lo slicing** con lunghezza minima dei segmenti più alta (0,5 mm) e deviazione bassa; controllare che la testina proceda fluida e che i blob spariscano **[P]** [5:59](https://youtu.be/Hvw3DrVAeTA?t=359), [6:53](https://youtu.be/Hvw3DrVAeTA?t=413).

## Cosa si può fare già nel modello

- Esportare la mesh (STL/3MF) con una risoluzione **adeguata, non eccessiva**: faccette molto più piccole della larghezza linea non aggiungono dettaglio stampabile e moltiplicano i movimenti corti **[D]**. In build123d/text-to-cad la tolleranza di tessellazione dell'esportazione regola questo.
- Per un estrusore Bowden l'ideale è un flusso di materiale sempre costante; gli estrusori diretti sono un po' migliori in questo **[P]** [2:20](https://youtu.be/Hvw3DrVAeTA?t=140): sui Bowden evitare i movimenti corti conta di più **[D]**.

## Esperienza

## Divergenze tra fonti

## Dubbi aperti

- Sui firmware a 32 bit e su Klipper (che pre-elabora il G-code) il problema dei segmenti corti dovrebbe essere molto più raro: la fonte stessa dice che oggi non dovrebbe succedere **[P]** [2:35](https://youtu.be/Hvw3DrVAeTA?t=155); non c'è una prova su macchine recenti.
- Nomi e significato delle impostazioni equivalenti in OrcaSlicer e PrusaSlicer non verificati (vedi in testa, **[D]**).
- Shrink line: la fonte rimanda a un video precedente del canale **[P]** [18:13](https://youtu.be/gVU5If1VsAM?t=1093), non ancora individuato.
