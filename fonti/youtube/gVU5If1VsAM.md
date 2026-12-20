# Filament Calibration Masterclass – 95% do it wrong!

- **Canale:** Factorian Designs
- **Link:** https://youtu.be/gVU5If1VsAM
- **Durata:** 19:25
- **Pubblicato:** 2026-03-26
- **Studiato il:** 2026-12-20
- **CAD nel video:** nessuna schermata CAD; schermate di OrcaSlicer (finestre di calibrazione, anteprima per flusso, velocità e G-code)
- **Contributi:** [calibrazione-filamento](../../schede/calibrazione-filamento.md) (temperatura, flusso volumetrico massimo, pressure advance anche adattivo, flow ratio, retrazione); [calibrazione](../../schede/calibrazione.md) (rimando); [costo-e-velocita](../../schede/costo-e-velocita.md) (flusso massimo come limite di velocità); [difetti-di-stampa](../../schede/difetti-di-stampa.md) (fori da retrazione alta, scolorimento con la ventola)

## Struttura

Video di calibrazione del filamento in OrcaSlicer, cinque prove in ordine: temperatura (1:55), flusso volumetrico massimo (4:14), pressure advance (7:23, adattivo 11:04), flow ratio (12:58), retrazione (15:07); confronto prima/dopo su PLA e TPU (16:48) e consigli finali (18:34). Sponsor a 6:46–7:20, saltato.

| Tratto | Contenuto |
|---|---|
| [0:00](https://youtu.be/gVU5If1VsAM?t=0) Calibration Basics for perfect results | OrcaSlicer per le prove, valori validi in ogni slicer; ordine delle prove; filamento asciutto |
| [1:55](https://youtu.be/gVU5If1VsAM?t=115) Best Temperature Setting for Strength & Detail? | Torre di temperatura: pareti, stringing, coni, ponti, sbalzi; a parità meglio la più alta |
| [4:14](https://youtu.be/gVU5If1VsAM?t=254) Increase 3D Print Speed Without Losing Quality | Prova di flusso volumetrico massimo: altezza del primo difetto → mm³/s, meno 10–20 % |
| [7:23](https://youtu.be/gVU5If1VsAM?t=443) Correct Pressure Advance / K-value settings! | PA pattern a velocità e accelerazione della parete esterna; il K vale per un flusso e un'accelerazione |
| [11:04](https://youtu.be/gVU5If1VsAM?t=664) Adaptive Pressure Advance Calibration Guide | Pressure advance adattivo: più coppie flusso/accelerazione, solo Klipper (sulle Bambu artefatti) |
| [12:58](https://youtu.be/gVU5If1VsAM?t=778) Best Flow Ratio Test To Fix Over/Under Extrusion | Prova flow ratio YOLO di Orca; niente prove con il calibro |
| [15:07](https://youtu.be/gVU5If1VsAM?t=907) Don't Ignore Retraction Distance Settings! | Torre di retrazione: primo anello senza fili; tenerla bassa ma mai zero |
| [16:48](https://youtu.be/gVU5If1VsAM?t=1008) Before And After Full Filament Calibration | Cubo prima/dopo: pareti e superficie superiore migliori (flow ratio), TPU da quasi non stampabile a ottimo |
| [18:34](https://youtu.be/gVU5If1VsAM?t=1114) More Tips You Should Remember for Calibration | Risultati diversi per macchina, ugello, estrusore e marca; una volta per filamento; calibrazioni automatiche spente |

## Note

- Numeri detti, per un PLA bianco opaco su stampante Bambu Lab: temperatura migliore 215–220 °C ([3:22](https://youtu.be/gVU5If1VsAM?t=202)); primo difetto a 33 mm = 21,4 mm³/s, scelto 17 contro 12 del profilo generico ([5:42](https://youtu.be/gVU5If1VsAM?t=342), [6:20](https://youtu.be/gVU5If1VsAM?t=380)); PA a 200 mm/s e 5000 mm/s² ([9:02](https://youtu.be/gVU5If1VsAM?t=542)); flow ratio −0,025 → 0,955 ([14:47](https://youtu.be/gVU5If1VsAM?t=887)).
- La "formula" alternativa per la retrazione si vede solo a schermo (16:31), non è detta.
- La trascrizione automatica scrive "Clipper" per Klipper e "clock" per clog.

## Altri argomenti

- materiali: [1:31](https://youtu.be/gVU5If1VsAM?t=91)–1:50, filamento asciutto e conservato ermetico con gel di silice incolore; [18:38](https://youtu.be/gVU5If1VsAM?t=1118)–18:55, stesso filamento in colori diversi dà quasi sempre gli stessi valori, marche diverse no.
- difetti-di-stampa: [16:01](https://youtu.be/gVU5If1VsAM?t=961)–16:12, retrazione alta che fa piccoli fori nella parete esterna, simili a quelli del filamento umido; [18:03](https://youtu.be/gVU5If1VsAM?t=1083)–18:18, scolorimento delle pareti del TPU ridotto abbassando la ventola, e una "shrink line" trattata in un video precedente del canale.
- costo-e-velocita: [4:15](https://youtu.be/gVU5If1VsAM?t=255)–4:34 e [17:40](https://youtu.be/gVU5If1VsAM?t=1060), il flusso volumetrico massimo è il vero limite di velocità; calibrato, +40 % sul PLA della prova.
