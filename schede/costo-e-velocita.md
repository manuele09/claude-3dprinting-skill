---
argomento: Costo e velocità di stampa
sinonimi: [costo di stampa, tempo di stampa, print time, stampare più veloce, print faster, fast printing, speed, velocità di stampa, print speed, profilo bozza, draft profile, draft settings, prototipazione rapida, rapid prototyping, risparmio di materiale, material usage, consumo di filamento, altezza strato, layer height, strati superiori e inferiori, top and bottom layers, horizontal shells, perimetri, wall loops, riempimento, infill density, cubic infill, accelerazione, acceleration, travel speed, flusso volumetrico massimo, max volumetric speed, produzione in serie, mass production, print farm]
fonti: [3kW9SnK4LKc, gVU5If1VsAM, 9ERY20MRJPo, TiEyFle6lTM, BWsUk1xSSn4]
regole: [orientamento-e-carichi]
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Costo e velocità di stampa

- **Cosa risolve:** ridurre tempo e materiale di un pezzo (prototipi, bozze, pezzi grandi, produzione in serie) senza cambiare hardware e senza perdere l'affidabilità della stampa.
- **Slicer:** tutti. Nomi in PrusaSlicer: *Layer height*, *Perimeters*, *Solid layers (horizontal shells) Top/Bottom*, *Fill density / Fill pattern*, *Speed for print moves*, *Acceleration control*; in OrcaSlicer / Bambu Studio: *Layer height*, *Wall loops*, *Top/Bottom shell layers*, *Sparse infill density / pattern*, *Speed*, *Acceleration*, *Max volumetric speed* nel profilo del filamento **[D]**.
- **Fonti:** [Maker's Muse, "3D Print parts TWICE as fast with simple slicer tweaks"](../fonti/youtube/3kW9SnK4LKc.md): limiti 1:11–2:54, strategia 2:54–4:06, profilo bozza 4:06–11:44, confronto 11:44–13:14 (PrusaSlicer 1.41, Prusa MK3, 2018).
  [Factorian Designs, "Filament Calibration Masterclass"](../fonti/youtube/gVU5If1VsAM.md): flusso volumetrico massimo 4:14–6:46, 17:40 (2026); dettagli in [calibrazione del filamento](calibrazione-filamento.md).
  Slant 3D, costo in produzione: [scatole elettriche](../fonti/youtube/9ERY20MRJPo.md) 4:26–4:50, 8:20–8:40, 10:25–10:45; [cerniere integrali](../fonti/youtube/TiEyFle6lTM.md) 5:28–5:45; [cerniere print-in-place](../fonti/youtube/BWsUk1xSSn4.md) 7:16–8:10.

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## In breve

1. **Il tempo cresce con il volume, non con la dimensione:** un pezzo scalato al 200% richiede circa 8 volte tempo e materiale **[P]** [0:59](https://youtu.be/3kW9SnK4LKc?t=59). Sui pezzi grandi e sui prototipi conviene un profilo apposito.
2. **Strato più alto:** passare da 0,15 a 0,3 mm dimezza circa il tempo; si perde definizione solo su dettagli fini e testo, quasi nulla su pareti verticali e superfici superiori **[P]** [3:36](https://youtu.be/3kW9SnK4LKc?t=216), [3:47](https://youtu.be/3kW9SnK4LKc?t=227). Con ugello da 0,4 mm, 0,3 mm è il compromesso dell'autore (≈ 0,75·d ugello **[D]**) **[P]** [5:17](https://youtu.be/3kW9SnK4LKc?t=317).
3. **Meno gusci e riempimento:** ogni perimetro in più aggiunge tempo a ogni strato; meno riempimento finisce prima e usa meno materiale **[P]** [5:27](https://youtu.be/3kW9SnK4LKc?t=327). I risparmi grossi vengono da strati superiori/inferiori e riempimento **[P]** [7:04](https://youtu.be/3kW9SnK4LKc?t=424), [7:19](https://youtu.be/3kW9SnK4LKc?t=439).
4. **Niente supporti né raft:** progettare il pezzo senza supporti (o con supporti disegnati nel modello) riduce molto il tempo; i supporti generati dallo slicer lo aumentano molto **[P]** [8:29](https://youtu.be/3kW9SnK4LKc?t=509), [8:33](https://youtu.be/3kW9SnK4LKc?t=513), [8:43](https://youtu.be/3kW9SnK4LKc?t=523).
5. **Velocità più alte su perimetri e strati pieni, il resto quasi invariato:** travel, accelerazioni e ponti lasciati ai valori predefiniti per non perdere affidabilità **[P]** [9:00](https://youtu.be/3kW9SnK4LKc?t=540), [9:21](https://youtu.be/3kW9SnK4LKc?t=561), [9:42](https://youtu.be/3kW9SnK4LKc?t=582).
6. **Il vero limite è il flusso volumetrico massimo** del filamento: la stampante rallenta da sola ogni movimento che lo supererebbe; calibrarlo può valere +40% di velocità **[P]** [4:26](https://youtu.be/gVU5If1VsAM?t=266), [17:40](https://youtu.be/gVU5If1VsAM?t=1060). Procedura in [calibrazione del filamento](calibrazione-filamento.md).

## Perché non si può andare veloci a piacere

Tre limiti **[P]** [1:17](https://youtu.be/3kW9SnK4LKc?t=77):
- **Fusione:** l'hotend deve fondere il filamento abbastanza in fretta e in modo controllato **[P]** [1:58](https://youtu.be/3kW9SnK4LKc?t=118). È il limite che il flusso volumetrico massimo misura **[D]**.
- **Raffreddamento:** se lo strato non si è solidificato prima del successivo, il pezzo cede e perde definizione **[P]** [2:12](https://youtu.be/3kW9SnK4LKc?t=132), [2:23](https://youtu.be/3kW9SnK4LKc?t=143).
- **Rigidezza del telaio:** a velocità alte risonanze, imprecisioni dimensionali e ghosting **[P]** [2:34](https://youtu.be/3kW9SnK4LKc?t=154), [2:41](https://youtu.be/3kW9SnK4LKc?t=161).
Quanto si può spingere dipende dalla macchina: hotend ed estrusore migliori permettono di più, cartuccia riscaldante o estrusore deboli di meno **[P]** [14:17](https://youtu.be/3kW9SnK4LKc?t=857).

## Impostazioni

Profilo "bozza" dell'autore su Prusa MK3 con ugello 0,4 mm e PLA, confrontato con il profilo di fabbrica 0,15 mm; è un punto di partenza dichiaratamente **prudente**, scelto per non avere fallimenti **[P]** [3:07](https://youtu.be/3kW9SnK4LKc?t=187).

| Parametro | Regola o valore indicativo | Effetto | Compromesso | Fonte |
|---|---|---|---|---|
| Altezza strato | ~0,75·d ugello (0,3 con ugello 0,4) contro 0,15 del profilo fine | circa metà del tempo | perde definizione su dettagli fini, testo, curve in Z | [P] [3:36](https://youtu.be/3kW9SnK4LKc?t=216), [5:17](https://youtu.be/3kW9SnK4LKc?t=317) |
| Altezza primo strato | 0,2 mm, non quella grossa degli altri strati | primo strato vicino al piano, adesione affidabile | — | [P] [6:38](https://youtu.be/3kW9SnK4LKc?t=398) |
| Perimetri | 2 (come il profilo fine); aumentarli se serve resistenza | ogni perimetro in meno risparmia tempo a ogni strato | resistenza | [P] [6:51](https://youtu.be/3kW9SnK4LKc?t=411) |
| Strati pieni superiori/inferiori | 3 e 3, contro 7 sopra e 5 sotto del profilo fine | grande risparmio di tempo | su superfici superiori ampie si vede il riempimento attraverso | [P] [7:04](https://youtu.be/3kW9SnK4LKc?t=424), [7:11](https://youtu.be/3kW9SnK4LKc?t=431), [12:35](https://youtu.be/3kW9SnK4LKc?t=755) |
| Riempimento | 10% cubico, contro 20% del profilo fine | grande risparmio di tempo e materiale; il cubico è un riempimento 3D, resistente in tutte le direzioni, e non allunga molto la stampa | pezzo meno resistente; il vantaggio del cubico è "discutibile" per l'autore stesso | [P] [7:19](https://youtu.be/3kW9SnK4LKc?t=439), [7:37](https://youtu.be/3kW9SnK4LKc?t=457), [7:52](https://youtu.be/3kW9SnK4LKc?t=472), [12:08](https://youtu.be/3kW9SnK4LKc?t=728) |
| Supporti, raft | nessuno; skirt di un solo giro per innescare l'estrusione | evita il tempo dei supporti generati | il pezzo va progettato per stare senza | [P] [8:11](https://youtu.be/3kW9SnK4LKc?t=491), [8:20](https://youtu.be/3kW9SnK4LKc?t=500) |
| Velocità perimetri / perimetri piccoli / esterni | circa il doppio del profilo fine: 100 / 50 / 70 mm/s contro 45 / 25 / 35 | meno tempo sulle pareti | superficie esterna meno curata | [P] [9:00](https://youtu.be/3kW9SnK4LKc?t=540), [V] [12:21](https://youtu.be/3kW9SnK4LKc?t=741) |
| Velocità riempimento / pieno / superiore | 250 / 250 / 100 mm/s contro 200 / 200 / 50 | — | superficie superiore più ruvida | [P] [9:00](https://youtu.be/3kW9SnK4LKc?t=540), [V] [12:21](https://youtu.be/3kW9SnK4LKc?t=741) |
| Ponti, gap fill | quasi predefiniti (60 mm/s per i ponti, 80 il gap fill): i ponti non vanno né troppo veloci né troppo lenti | ponti affidabili | — | [P] [9:13](https://youtu.be/3kW9SnK4LKc?t=553), [V] [9:05](https://youtu.be/3kW9SnK4LKc?t=545) |
| Travel | predefinito | — | aumentarlo troppo fa vibrare la macchina e può staccare i pezzi dal piano | [P] [9:21](https://youtu.be/3kW9SnK4LKc?t=561) |
| Accelerazioni | predefinite | più alte: si arriva prima alla velocità impostata | più alte: artefatti e ghosting | [P] [9:42](https://youtu.be/3kW9SnK4LKc?t=582), [9:55](https://youtu.be/3kW9SnK4LKc?t=595) |
| Temperatura ugello | più alta del profilo normale: 210 °C per il PLA, contro 185–200 abituali (circa +10 °C **[D]**) | la plastica resta fusa anche dove la velocità sale, niente sottoestrusione; adesione tra strati migliore, pezzi più resistenti | finitura un po' peggiore; i supporti si staccano meno facilmente | [P] [10:20](https://youtu.be/3kW9SnK4LKc?t=620), [10:33](https://youtu.be/3kW9SnK4LKc?t=633), [10:44](https://youtu.be/3kW9SnK4LKc?t=644), [11:20](https://youtu.be/3kW9SnK4LKc?t=680) |
| Flusso volumetrico massimo | dalla prova del filamento, meno 10–20% | è il tetto reale della velocità | troppo alto: difetti, intasamenti | [P] [4:26](https://youtu.be/gVU5If1VsAM?t=266), vedi [calibrazione del filamento](calibrazione-filamento.md) |

Le velocità sono quelle di una macchina del 2018 senza compensazione delle risonanze: su stampanti moderne i numeri assoluti sono superati, resta valido il criterio (alzare pareti e strati pieni, lasciare travel e accelerazioni dove la macchina è affidabile, controllare che il flusso massimo non tagli la velocità) **[D]**.

Risultato sullo stesso pezzo grande, a piatto pieno, stime dello slicer: profilo bozza **circa 11 h e 245 g**, profilo fine 0,15 mm **circa 27,7 h e 311 g**: meno della metà del tempo, circa un quinto di materiale in meno **[V]** [11:28](https://youtu.be/3kW9SnK4LKc?t=688), [13:08](https://youtu.be/3kW9SnK4LKc?t=788). La stima di 11 h si è rivelata giusta in stampa **[P]** [11:35](https://youtu.be/3kW9SnK4LKc?t=695), [13:07](https://youtu.be/3kW9SnK4LKc?t=787). Il pezzo bozza non si spezza a mano tirando con tutta la forza **[P]** [5:58](https://youtu.be/3kW9SnK4LKc?t=358).

## Procedura (profilo bozza)

1. Parti dal profilo affidabile della macchina e salvane una copia "bozza" **[D]**.
2. Alza l'altezza strato verso ~0,75·d ugello, lasciando il primo strato sottile **[P]** [5:17](https://youtu.be/3kW9SnK4LKc?t=317), [6:38](https://youtu.be/3kW9SnK4LKc?t=398).
3. Riduci strati pieni superiori/inferiori e riempimento; lascia 2 perimetri **[P]** [6:51](https://youtu.be/3kW9SnK4LKc?t=411), [7:04](https://youtu.be/3kW9SnK4LKc?t=424), [7:19](https://youtu.be/3kW9SnK4LKc?t=439).
4. Alza le velocità di pareti e strati pieni; travel e accelerazioni restano come sono **[P]** [9:00](https://youtu.be/3kW9SnK4LKc?t=540), [9:42](https://youtu.be/3kW9SnK4LKc?t=582).
5. Alza un po' la temperatura dell'ugello **[P]** [10:20](https://youtu.be/3kW9SnK4LKc?t=620). Controlla nell'anteprima, vista *velocità* o *flusso*, che le velocità impostate siano davvero raggiunte e non tagliate dal flusso massimo **[D]**.
6. Confronta la stima dello slicer con il profilo normale e stampa un pezzo di prova **[P]** [13:07](https://youtu.be/3kW9SnK4LKc?t=787).
7. Per i pezzi finali basta alzare riempimento e perimetri sullo stesso profilo **[P]** [13:54](https://youtu.be/3kW9SnK4LKc?t=834).

## Cosa si può fare già nel modello

- **Progettare senza supporti**, o con supporti disegnati nel modello, è la scelta che fa risparmiare più tempo **[P]** [8:29](https://youtu.be/3kW9SnK4LKc?t=509), [8:33](https://youtu.be/3kW9SnK4LKc?t=513).
- **Poca superficie sul piano:** in produzione una grande faccia appoggiata al piano costa molto e non porta vantaggi; inoltre i pezzi con molta superficie a contatto non si staccano dalle macchine che espellono i pezzi da sole **[P]** [4:37](https://youtu.be/9ERY20MRJPo?t=277), [4:48](https://youtu.be/9ERY20MRJPo?t=288), [8:21](https://youtu.be/9ERY20MRJPo?t=501). Vedi [orientamento e carichi](../regole/orientamento-e-carichi.md).
- **Meno feature sporgenti:** in una scatola per PCB la sede incassata nel fondo richiede un po' meno tempo e materiale delle colonnine, perché non ci sono le colonnine; guadagno piccolo (stima dello slicer), il vantaggio vero è il montaggio **[P]** [10:25](https://youtu.be/9ERY20MRJPo?t=625), [10:41](https://youtu.be/9ERY20MRJPo?t=641). Vedi [contenitori e coperchi](contenitori-e-coperchi.md).
- **Feature robuste rispetto al processo:** una cerniera integrale semplice non aggiunge costo, una più complessa può alzare gli scarti in serie se non è progettata bene **[P]** [5:34](https://youtu.be/TiEyFle6lTM?t=334), [5:37](https://youtu.be/TiEyFle6lTM?t=337). Un pezzo progettato bene funziona con qualunque altezza strato, riempimento e materiale, e quindi si può stampare col profilo più rapido **[P]** [7:52](https://youtu.be/BWsUk1xSSn4?t=472).
- Le pareti verticali e le superfici superiori non soffrono strati alti; testo e dettagli fini sì: se possibile tienili sulle facce superiori o verticali, o ingranditi **[P]** [3:47](https://youtu.be/3kW9SnK4LKc?t=227), **[D]** per il consiglio.

## Esperienza

## Divergenze tra fonti

## Dubbi aperti
- Il vantaggio del riempimento cubico rispetto al rettilineo è un parere dell'autore, non misurato **[P]** [7:52](https://youtu.be/3kW9SnK4LKc?t=472): serve una prova (CNC Kitchen) da collegare quando si studia pareti-e-riempimento.
- Nessuna fonte studiata misura velocità e accelerazioni su stampanti moderne con input shaping: i valori della tabella sono di una MK3 del 2018.
