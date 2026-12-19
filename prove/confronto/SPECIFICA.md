# Specifica comune: custodia per Raspberry Pi Zero con coperchio a scatto

Processo: FDM, PLA, strato 0.2 mm, ugello 0.4 mm. Unità mm. Due parti separate: BASE e COPERCHIO.

## Scheda da ospitare
- Scheda 65 x 30 mm, spessore 1.6 mm. Componenti alti fino a 6 mm sopra la scheda.
- 4 fori di fissaggio Ø2.75 a 3.5 mm dai bordi (interasse 58 x 23 mm).

## BASE
1. Guscio aperto in alto: gioco interno 1.0 mm attorno alla scheda su ogni lato; parete 2.0 mm; fondo 2.0 mm.
2. Altezza interna tale che sopra i componenti restino 2 mm sotto il coperchio.
3. 4 colonnine Ø6 alte 4 mm (dal fondo) in corrispondenza dei fori della scheda, con foro Ø2.2 profondo 4 mm per vite autofilettante M2.5.
4. Un'apertura rettangolare 12 x 6 mm su un lato corto, centrata, con il bordo inferiore a filo della superficie superiore della scheda.
5. Spigoli verticali esterni raccordati R3.
6. Due finestre (una per lato lungo) per agganciare gli incastri a scatto del coperchio.

## COPERCHIO
7. Piastra spessa 2.0 mm, stessa impronta esterna della base (con gli stessi raccordi R3).
8. Un bordo di centraggio che entra nella base con gioco 0.2 mm per lato, alto 3 mm.
9. Due incastri a scatto a sbalzo (cantilever) sui lati lunghi che si agganciano nelle finestre della base. Dimensionali tu, in modo ragionevole per il PLA.
10. 5 feritoie di ventilazione 20 x 2 mm nel coperchio.
11. Smusso 0.5 mm sullo spigolo esterno superiore del coperchio.

## Stampa
12. Entrambe le parti modellate già orientate per la stampa (base sul fondo, coperchio con la faccia esterna sul piatto), senza supporti.

## Parametrico
13. Tutte le misure principali come parametri modificabili (dimensioni scheda, gioco, pareti, altezze).
14. A modello finito, applica una MODIFICA: scheda 85 x 56 mm (Raspberry Pi 4) con fori a interasse 58 x 49 mm, sempre a 3.5 mm dai bordi a partire dal bordo corto di sinistra e dal bordo lungo inferiore. Esporta di nuovo.

## Consegna (nella tua cartella di lavoro)
- base.step, coperchio.step, base.stl, coperchio.stl (versione Pi Zero)
- base_pi4.step, coperchio_pi4.step (dopo la modifica)
- almeno un'immagine di anteprima di ciascuna parte e una dell'assieme (coperchio montato sulla base)
- il sorgente parametrico del modello
