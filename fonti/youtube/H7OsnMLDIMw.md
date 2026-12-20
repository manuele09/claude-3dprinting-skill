# Calibration Cubes: More Harm Than Good?

- **Canale:** CNC Kitchen
- **Link:** https://youtu.be/H7OsnMLDIMw
- **Durata:** 16:10
- **Pubblicato:** 2024-01-27
- **Studiato il:** 2026-12-20
- **CAD nel video:** nessuna schermata CAD; grafici dei risultati e foglio di calcolo del CaliFlower
- **Contributi:** [calibrazione](../../schede/calibrazione.md) ((precisione dimensionale XY: limiti del cubo, pezzo di misura, skew, ritiro per materiale, misure su 13 stampanti))

## Struttura

Video di calibrazione, non di un pezzo: critica al cubo (1:17–4:56), metodo alternativo con il CaliFlower (5:08–7:30), correzione (9:40–12:10), confronto tra stampanti (12:10–14:50). Le conclusioni sono a 10:39–12:10 e 14:30–15:20.

| Tratto | Contenuto |
|---|---|
| [0:00](https://youtu.be/H7OsnMLDIMw?t=0) Introduction | Tesi: il cubo di calibrazione non serve a tarare le dimensioni |
| [0:49](https://youtu.be/H7OsnMLDIMw?t=49) Anecdote | Coperchio che non combacia su una stampante nuova non calibrata |
| [1:17](https://youtu.be/H7OsnMLDIMw?t=77) 3D Printer Calibration | Come si usa di solito il cubo (misura → passi/mm) e perché peggiora |
| [2:09](https://youtu.be/H7OsnMLDIMw?t=129) Accuracy of a 3D Printer | Dimensione = movimenti + schiacciamento della linea + ritiro termico |
| [3:05](https://youtu.be/H7OsnMLDIMw?t=185) The letdowns of Calibration Cubes | Piede d'elefante, spigoli, sovra/sottoestrusione, errore del calibro su 20 mm |
| [4:10](https://youtu.be/H7OsnMLDIMw?t=250) 3D Printer Skew | Skew: assi XY non a 90°, si misura con le diagonali; conta per i pezzi accoppiati |
| [5:08](https://youtu.be/H7OsnMLDIMw?t=308) The CaliFlower | Pezzo di misura alternativo (Vector 3D) con foglio di calcolo |
| [5:41](https://youtu.be/H7OsnMLDIMw?t=341) Calibrating my RatRig | Profilo filamento prima; criteri di progetto del pezzo; come misurare |
| [8:01](https://youtu.be/H7OsnMLDIMw?t=481) Sponsor | Sponsor, saltato |
| [9:40](https://youtu.be/H7OsnMLDIMw?t=580) Applying Calibration | Correzione skew nel firmware; ritiro per materiale invece dei passi/mm; PLA/PETG/ABS/ASA |
| [12:10](https://youtu.be/H7OsnMLDIMw?t=730) Testing my 3D Printers | Errore di scala e skew su 11–13 stampanti |
| [14:30](https://youtu.be/H7OsnMLDIMw?t=870) Which Skew is acceptable? | Sotto 0,1° è normale |
| [14:50](https://youtu.be/H7OsnMLDIMw?t=890) Uses for the Calibration Cube | Il cubo serve a giudicare la qualità, non le dimensioni |

## Note

- Numeri letti dai grafici (la trascrizione automatica perde lo zero: ".35%" = 0,35 %, "4°" = 0,4°): RatRig X −0,38 %, Y −0,30 %, skew 0,40°, interne −0,24 %, esterne −0,44 % ([9:41](https://youtu.be/H7OsnMLDIMw?t=581)); ritiro PLA ~0,34 %, PETG ~0,38 %, ABS ~0,65 %, ASA ~0,69 % ([11:18](https://youtu.be/H7OsnMLDIMw?t=678)); errore medio in PLA tra −0,03 % e −0,45 % ([13:00](https://youtu.be/H7OsnMLDIMw?t=780)); skew 0,00–0,54° ([13:55](https://youtu.be/H7OsnMLDIMw?t=835)).
- Il CaliFlower è a pagamento (Vector 3D); qui si descrivono solo i criteri di progetto del pezzo di misura.

## Altri argomenti

- tolleranze-e-accoppiamenti: [10:39](https://youtu.be/H7OsnMLDIMw?t=639)–11:46, ritiro diverso per materiale (PLA ~0,35 %, ABS/ASA ~0,7 %) e skew che impedisce a scatola e coperchio di combaciare.
- materiali: [11:08](https://youtu.be/H7OsnMLDIMw?t=668)–11:31, ritiro termico misurato per PLA, PETG, ABS, ASA sulla stessa stampante.
- qualita-superficiale: [14:50](https://youtu.be/H7OsnMLDIMw?t=890)–15:15, cosa dice un cubo su estrusione costante, artefatti verticali, pressure advance, raffreddamento e sbalzi.
