---
argomento: Calibrazione
sinonimi: [calibrazione, calibration, primo strato, first layer, initial layer, adesione al piano, bed adhesion, livellamento, bed leveling, z offset, squish, skirt, brim, raft, first layer speed, initial layer height, initial layer line width, no cooling for the first layers]
fonti: [Fo42S22BTwg]
regole: []
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Calibrazione

- **Cosa risolve:** mettere a punto stampante e slicer perché il pezzo parta bene e venga come progettato; per ora copre il **primo strato** (adesione, uniformità, distacco pulito).
- **Slicer:** tutti. Nomi in OrcaSlicer / Bambu Studio: *Initial layer height*, *Initial layer speed*, *Initial layer line width*, *No cooling for the first N layers*, *Skirt loops / Skirt distance*, *Brim type / width*, *Raft layers*; in PrusaSlicer *First layer height / speed / extrusion width*, *Disable fan for the first N layers*, *Skirt*, *Brim*, *Raft layers* **[D]**.
- **Fonti:** [Maker's Muse, "How to get the Perfect First Layer"](../fonti/youtube/Fo42S22BTwg.md): impostazioni 2:13–4:56, risultato 5:01–5:40 (Simplify3D, 2016).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## In breve

Primo strato:
1. Prima delle impostazioni: **piano livellato e altezza dell'ugello corretta**, verificati con una stampa piatta e larga prima di un pezzo complesso **[P]** [0:32](https://youtu.be/Fo42S22BTwg?t=32), [0:51](https://youtu.be/Fo42S22BTwg?t=51).
2. Usa le impostazioni **del solo primo strato**: cambiano il primo strato senza toccare il resto della stampa **[P]** [2:03](https://youtu.be/Fo42S22BTwg?t=123).
3. **Più lento**, **ugello un po' più vicino al piano** (strato più schiacciato), e se serve **più largo** **[P]** [2:29](https://youtu.be/Fo42S22BTwg?t=149), [2:42](https://youtu.be/Fo42S22BTwg?t=162).
4. **Ventola spenta sul primo strato**: deve depositarsi caldo e raffreddarsi piano per attaccarsi meglio **[P]** [3:07](https://youtu.be/Fo42S22BTwg?t=187).
5. Sempre uno **skirt** per innescare l'estrusore; **brim** o **raft** solo per i pezzi che li richiedono **[P]** [3:40](https://youtu.be/Fo42S22BTwg?t=220), [4:01](https://youtu.be/Fo42S22BTwg?t=241), [4:36](https://youtu.be/Fo42S22BTwg?t=276).

## Impostazioni

| Parametro | Regola o valore indicativo | Effetto | Compromesso | Fonte |
|---|---|---|---|---|
| Velocità primo strato | ~50% della velocità normale (punto di partenza) | filo che si attacca meglio [D] | primo strato più lungo [D] | [P] [2:29](https://youtu.be/Fo42S22BTwg?t=149) |
| Altezza primo strato (o z-offset) | ~90% dello strato normale, "niente di estremo" (punto di partenza) | strato più schiacciato, più adesione | troppo vicino: le linee si sovrappongono | [P] [2:35](https://youtu.be/Fo42S22BTwg?t=155), [5:23](https://youtu.be/Fo42S22BTwg?t=323) |
| Larghezza linea primo strato | aumentarla solo se serve (nella prova lasciata al 100%) | più plastica sul primo strato | — | [P] [2:42](https://youtu.be/Fo42S22BTwg?t=162) |
| Ventola per strato | 0 sul primo strato, normale dal secondo | adesione migliore | — | [P] [3:07](https://youtu.be/Fo42S22BTwg?t=187), [3:25](https://youtu.be/Fo42S22BTwg?t=205) |
| Skirt | qualche giro staccato dal pezzo; non importa com'è | innesca l'ugello prima del pezzo: primo strato molto migliore | — | [P] [3:40](https://youtu.be/Fo42S22BTwg?t=220) |
| Brim (skirt a distanza 0) | 4 giri o più attaccati al pezzo | più superficie: adesione, meno warping, pezzi alti o instabili non si ribaltano | da rifilare | [P] [4:01](https://youtu.be/Fo42S22BTwg?t=241), [4:11](https://youtu.be/Fo42S22BTwg?t=251) |
| Raft | per pezzi delicati, forme strane o con molti supporti | base sacrificale: perdona un livellamento imperfetto | tempo, materiale, fatica a staccarlo, fondo più ruvido | [P] [4:23](https://youtu.be/Fo42S22BTwg?t=263), [4:36](https://youtu.be/Fo42S22BTwg?t=276), [4:53](https://youtu.be/Fo42S22BTwg?t=293), [5:57](https://youtu.be/Fo42S22BTwg?t=357) |

- Skirt e brim sono quasi sinonimi: staccato dal pezzo è skirt, attaccato è brim **[P]** [4:11](https://youtu.be/Fo42S22BTwg?t=251).
- Gli slicer attuali hanno un parametro *brim* separato dallo skirt; l'effetto è lo stesso **[D]**.

## Procedura (calibrazione o diagnosi)

Primo strato:
1. Livella il piano e regola l'altezza dell'ugello; stampa una forma piatta e larga per controllarli **[P]** [0:51](https://youtu.be/Fo42S22BTwg?t=51).
2. Stampa un **disco sottile con un motivo** di linee in più direzioni: costringe l'ugello a percorsi vari **[P][V]** [1:33](https://youtu.be/Fo42S22BTwg?t=93).
3. Sintomi di primo strato non corretto: l'ugello entra nel pezzo senza estrudere subito e il filo non si attacca, anzi l'ugello lo trascina via **[P][V]** [1:58](https://youtu.be/Fo42S22BTwg?t=118). → skirt, velocità ridotta, strato più schiacciato.
4. Obiettivo: **niente vuoti né linee sfilacciate**, pezzo ben attaccato **[P][V]** [5:01](https://youtu.be/Fo42S22BTwg?t=301).
5. Se le linee si **sovrappongono** leggermente, si può rialzare un po' il primo strato; su un piano a livellamento manuale un **leggero eccesso** di materiale è preferibile a un difetto, perché garantisce l'adesione **[P]** [5:23](https://youtu.be/Fo42S22BTwg?t=323), [5:34](https://youtu.be/Fo42S22BTwg?t=334). Oltre si va per rendimenti decrescenti **[P]** [5:21](https://youtu.be/Fo42S22BTwg?t=321).

## Cosa si può fare già nel modello

- La faccia sul piano ne prende la finitura: lucida su vetro o piani lisci, opaca su piani testurizzati; con il raft è più ruvida **[P]** [5:47](https://youtu.be/Fo42S22BTwg?t=347), [5:57](https://youtu.be/Fo42S22BTwg?t=357). Se la faccia inferiore è a vista, scegli il piano, non il raft **[D]**.
- Pezzi alti e instabili possono ribaltarsi in stampa: il brim li tiene **[P]** [4:11](https://youtu.be/Fo42S22BTwg?t=251); nel modello si può allargare la base o aggiungere orecchie di appoggio da tagliare **[D]**.

## Esperienza

## Divergenze tra fonti

## Dubbi aperti
- Valori percentuali da Simplify3D 2016 su una sola stampante: punti di partenza, non tarature. Le stampanti attuali con livellamento automatico e profili di fabbrica potrebbero non averne bisogno.
- Mancano: calibrazione di flusso, pressure advance, temperatura, retrazione (altre fonti del piano).
