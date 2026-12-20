---
argomento: Calibrazione
sinonimi: [calibrazione, calibration, primo strato, first layer, initial layer, adesione al piano, bed adhesion, livellamento, bed leveling, z offset, squish, skirt, brim, raft, first layer speed, initial layer height, initial layer line width, no cooling for the first layers, precisione dimensionale, dimensional accuracy, cubo di calibrazione, calibration cube, XYZ cube, califlower, steps per mm, passi per mm, skew, squadratura assi, ortogonalità XY, axis skew compensation, ritiro, shrinkage, fattore di ritiro, scaling factor, filament shrinkage, calibrazione del filamento]
fonti: [Fo42S22BTwg, H7OsnMLDIMw, gVU5If1VsAM]
regole: []
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Calibrazione

- **Cosa risolve:** mettere a punto stampante e slicer perché il pezzo parta bene e venga come progettato; per ora copre il **primo strato** (adesione, uniformità, distacco pulito) e la **precisione dimensionale** in XY (dimensioni, ritiro del materiale, squadratura degli assi). Il profilo del filamento (temperatura, flusso massimo, pressure advance, flow ratio, retrazione) è in [calibrazione del filamento](calibrazione-filamento.md).
- **Slicer:** tutti. Nomi in OrcaSlicer / Bambu Studio: *Initial layer height*, *Initial layer speed*, *Initial layer line width*, *No cooling for the first N layers*, *Skirt loops / Skirt distance*, *Brim type / width*, *Raft layers*; in PrusaSlicer *First layer height / speed / extrusion width*, *Disable fan for the first N layers*, *Skirt*, *Brim*, *Raft layers*; ritiro in Orca/Bambu *Shrinkage (XY)* nel profilo del filamento, in Cura *Scaling Factor Shrinkage Compensation*; skew nel firmware (Klipper `[skew_correction]`, Marlin/RRF `M852`/`M556`) **[D]**.
- **Fonti:** [Maker's Muse, "How to get the Perfect First Layer"](../fonti/youtube/Fo42S22BTwg.md): impostazioni 2:13–4:56, risultato 5:01–5:40 (Simplify3D, 2016).
  [CNC Kitchen, "Calibration Cubes: More Harm Than Good?"](../fonti/youtube/H7OsnMLDIMw.md): limiti del cubo 2:09–4:56, pezzo di misura e procedura 5:08–7:30, compensazione 9:40–12:10, prove su 13 stampanti 12:10–14:50 (2024).
  [Factorian Designs, "Filament Calibration Masterclass"](../fonti/youtube/gVU5If1VsAM.md): profilo del filamento, studiato in [calibrazione del filamento](calibrazione-filamento.md) (2026).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## In breve

Primo strato:
1. Prima delle impostazioni: **piano livellato e altezza dell'ugello corretta**, verificati con una stampa piatta e larga prima di un pezzo complesso **[P]** [0:32](https://youtu.be/Fo42S22BTwg?t=32), [0:51](https://youtu.be/Fo42S22BTwg?t=51).
2. Usa le impostazioni **del solo primo strato**: cambiano il primo strato senza toccare il resto della stampa **[P]** [2:03](https://youtu.be/Fo42S22BTwg?t=123).
3. **Più lento**, **ugello un po' più vicino al piano** (strato più schiacciato), e se serve **più largo** **[P]** [2:29](https://youtu.be/Fo42S22BTwg?t=149), [2:42](https://youtu.be/Fo42S22BTwg?t=162).
4. **Ventola spenta sul primo strato**: deve depositarsi caldo e raffreddarsi piano per attaccarsi meglio **[P]** [3:07](https://youtu.be/Fo42S22BTwg?t=187).
5. Sempre uno **skirt** per innescare l'estrusore; **brim** o **raft** solo per i pezzi che li richiedono **[P]** [3:40](https://youtu.be/Fo42S22BTwg?t=220), [4:01](https://youtu.be/Fo42S22BTwg?t=241), [4:36](https://youtu.be/Fo42S22BTwg?t=276).

Precisione dimensionale (XY):
1. **Non tarare i passi/mm con il cubo di calibrazione**: le sue misure esterne sono falsate da piede d'elefante, spigoli sovraestrusi e sovra/sottoestrusione, e su 20 mm l'errore del calibro pesa troppo; spesso si peggiora la macchina **[P]** [1:46](https://youtu.be/H7OsnMLDIMw?t=106), [3:20](https://youtu.be/H7OsnMLDIMw?t=200), [3:39](https://youtu.be/H7OsnMLDIMw?t=219).
2. La dimensione di un pezzo non dipende solo dai movimenti della testina: contano **quanto si schiaccia la linea** e il **ritiro termico** del materiale **[P]** [2:26](https://youtu.be/H7OsnMLDIMw?t=146).
3. Prima metti a punto il profilo del filamento (temperatura, flusso, retrazione, pressure advance), poi misura un **pezzo grande** con quote interne ed esterne e diagonali **[P]** [5:51](https://youtu.be/H7OsnMLDIMw?t=351), [6:16](https://youtu.be/H7OsnMLDIMw?t=376).
4. Correggi lo **skew** (assi X e Y non a 90°) nel firmware: è della stampante, non del materiale **[P]** [4:23](https://youtu.be/H7OsnMLDIMw?t=263), [11:08](https://youtu.be/H7OsnMLDIMw?t=668).
5. Correggi la dimensione con un **fattore di ritiro per materiale** nello slicer; i passi/mm solo se stampi sempre lo stesso materiale **[P]** [10:43](https://youtu.be/H7OsnMLDIMw?t=643), [11:31](https://youtu.be/H7OsnMLDIMw?t=691).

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
| Fattore di ritiro (*Shrinkage XY*) | per materiale, dalla misura di un pezzo grande | compensa il ritiro termico, diverso tra materiali | un fattore unico per X e Y non basta se X e Y sbagliano in modo diverso: allora scala X e Y separatamente o tocca i passi/mm | [P] [10:43](https://youtu.be/H7OsnMLDIMw?t=643), [11:31](https://youtu.be/H7OsnMLDIMw?t=691), [13:03](https://youtu.be/H7OsnMLDIMw?t=783) |
| Passi/mm (firmware) | non toccarli con il cubo; solo se si stampa un solo materiale | corregge la scala in modo globale | vale per tutti i materiali, che ritirano in modo diverso | [P] [1:46](https://youtu.be/H7OsnMLDIMw?t=106), [10:39](https://youtu.be/H7OsnMLDIMw?t=639) |
| Compensazione skew | angolo misurato sulle diagonali del pezzo di prova; Klipper: riga in configurazione + comando nel G-code di inizio; Marlin/RepRapFirmware: comando dedicato | assi effettivamente a 90°: coperchi e parti accoppiate combaciano | su firmware chiusi solo plugin OctoPrint o post-processing del G-code, oppure squadrare la meccanica | [P] [9:52](https://youtu.be/H7OsnMLDIMw?t=592), [10:13](https://youtu.be/H7OsnMLDIMw?t=613), [10:20](https://youtu.be/H7OsnMLDIMw?t=620) |

- Skirt e brim sono quasi sinonimi: staccato dal pezzo è skirt, attaccato è brim **[P]** [4:11](https://youtu.be/Fo42S22BTwg?t=251).
- Gli slicer attuali hanno un parametro *brim* separato dallo skirt; l'effetto è lo stesso **[D]**.

## Procedura (calibrazione o diagnosi)

Primo strato:
1. Livella il piano e regola l'altezza dell'ugello; stampa una forma piatta e larga per controllarli **[P]** [0:51](https://youtu.be/Fo42S22BTwg?t=51).
2. Stampa un **disco sottile con un motivo** di linee in più direzioni: costringe l'ugello a percorsi vari **[P][V]** [1:33](https://youtu.be/Fo42S22BTwg?t=93).
3. Sintomi di primo strato non corretto: l'ugello entra nel pezzo senza estrudere subito e il filo non si attacca, anzi l'ugello lo trascina via **[P][V]** [1:58](https://youtu.be/Fo42S22BTwg?t=118). → skirt, velocità ridotta, strato più schiacciato.
4. Obiettivo: **niente vuoti né linee sfilacciate**, pezzo ben attaccato **[P][V]** [5:01](https://youtu.be/Fo42S22BTwg?t=301).
5. Se le linee si **sovrappongono** leggermente, si può rialzare un po' il primo strato; su un piano a livellamento manuale un **leggero eccesso** di materiale è preferibile a un difetto, perché garantisce l'adesione **[P]** [5:23](https://youtu.be/Fo42S22BTwg?t=323), [5:34](https://youtu.be/Fo42S22BTwg?t=334). Oltre si va per rendimenti decrescenti **[P]** [5:21](https://youtu.be/Fo42S22BTwg?t=321).

Precisione dimensionale e skew:
1. Profilo del filamento già tarato: temperatura, flusso, retrazione, pressure advance **[P]** [5:51](https://youtu.be/H7OsnMLDIMw?t=351) ; le prove del filamento vanno fatte in ordine, perché ognuna influenza le successive **[P]** [1:19](https://youtu.be/gVU5If1VsAM?t=79) (procedura in [calibrazione del filamento](calibrazione-filamento.md)).
2. Stampa un **pezzo di misura grande** (nel video ~150 mm) invece del cubo: l'errore del calibro conta meno **[P]** [6:16](https://youtu.be/H7OsnMLDIMw?t=376). Deve avere:
   - punti di misura su **facce piane**, lontano da testo e spigoli **[P]** [6:23](https://youtu.be/H7OsnMLDIMw?t=383);
   - **smussi sopra e sotto**, così piede d'elefante e strati superiori schiacciati non entrano nella misura **[P]** [6:23](https://youtu.be/H7OsnMLDIMw?t=383);
   - ogni quota sia **esterna sia interna**: la media annulla sovra e sottoestrusione, che allargano l'una e restringono l'altra **[P]** [6:35](https://youtu.be/H7OsnMLDIMw?t=395), [6:39](https://youtu.be/H7OsnMLDIMw?t=399);
   - due **diagonali** di un quadrato: se differiscono la stampante è storta (skew) **[P]** [4:49](https://youtu.be/H7OsnMLDIMw?t=289);
   - battute che fissano dove appoggiare il calibro, per misure ripetibili **[P]** [7:48](https://youtu.be/H7OsnMLDIMw?t=468).
   Il pezzo usato nel video è il *CaliFlower* (Vector 3D, a pagamento, con foglio di calcolo che dà le correzioni) **[P]** [5:12](https://youtu.be/H7OsnMLDIMw?t=312).
3. Misura con un calibro buono, a **pressione costante**, parallelo al pezzo; ogni quota **tre volte** **[P]** [6:57](https://youtu.be/H7OsnMLDIMw?t=417), [7:03](https://youtu.be/H7OsnMLDIMw?t=423), [7:08](https://youtu.be/H7OsnMLDIMw?t=428).
4. Correggi prima lo skew, poi il ritiro per materiale; ristampa il pezzo per controllare **[P]** [11:38](https://youtu.be/H7OsnMLDIMw?t=698).
5. Atteso: errore della macchina ridotto di circa **un ordine di grandezza**; ~0,1 mm basta per la maggior parte degli usi **[P]** [11:55](https://youtu.be/H7OsnMLDIMw?t=715), [12:05](https://youtu.be/H7OsnMLDIMw?t=725).

6. Il cubo di calibrazione resta utile per **giudicare la qualità** in poco materiale: facce piane (consistenza dell'estrusione, artefatti verticali), spigoli (pressure advance), faccia superiore (sovra/sottoestrusione), lettere (raffreddamento e sbalzi) **[P]** [14:56](https://youtu.be/H7OsnMLDIMw?t=896), [15:01](https://youtu.be/H7OsnMLDIMw?t=901), [15:03](https://youtu.be/H7OsnMLDIMw?t=903), [15:09](https://youtu.be/H7OsnMLDIMw?t=909).
Misure della prova (CNC Kitchen, CaliFlower, 2024):
- RatRig V-Core 3 autocostruita, prima della correzione: X −0,38 %, Y −0,30 %, skew 0,40°; dopo la correzione skew 0,00° **[M][V]** [9:41](https://youtu.be/H7OsnMLDIMw?t=581), [13:18](https://youtu.be/H7OsnMLDIMw?t=798). La sola misura esterna dava −0,44 %, la sola interna −0,24 % **[V]** [9:41](https://youtu.be/H7OsnMLDIMw?t=581): con il cubo (solo misure esterne) si sarebbe sbagliata la correzione **[D]**.
- Ritiro sulla stessa stampante: PLA ~0,35 %, PETG ~0,4 %, ABS e ASA ~0,7 % **[M]** [11:15](https://youtu.be/H7OsnMLDIMw?t=675).
- 11 stampanti in PLA: **tutti i pezzi più piccoli** del nominale, da ~0 a ~0,45 %, anche con lo stesso filamento: l'errore di scala è soprattutto ritiro termico, e alcuni produttori lo compensano già **[M]** [12:36](https://youtu.be/H7OsnMLDIMw?t=756), [12:47](https://youtu.be/H7OsnMLDIMw?t=767).
- Skew: la maggior parte delle stampanti commerciali ≤ 0,03°; fino a 0,09° su una, 0,32° su una Snapmaker J1S, 0,54° su un'A1 Mini di preserie (1,7 mm di spostamento su tutto il piano di un'A1) **[M]** [13:50](https://youtu.be/H7OsnMLDIMw?t=830), [14:12](https://youtu.be/H7OsnMLDIMw?t=852). Sotto 0,1° è normale **[P]** [14:44](https://youtu.be/H7OsnMLDIMw?t=884).

## Cosa si può fare già nel modello

- La faccia sul piano ne prende la finitura: lucida su vetro o piani lisci, opaca su piani testurizzati; con il raft è più ruvida **[P]** [5:47](https://youtu.be/Fo42S22BTwg?t=347), [5:57](https://youtu.be/Fo42S22BTwg?t=357). Se la faccia inferiore è a vista, scegli il piano, non il raft **[D]**.
- Pezzi alti e instabili possono ribaltarsi in stampa: il brim li tiene **[P]** [4:11](https://youtu.be/Fo42S22BTwg?t=251); nel modello si può allargare la base o aggiungere orecchie di appoggio da tagliare **[D]**.

- Lo skew conta solo per i pezzi che si **accoppiano** (scatola e coperchio): per pezzi estetici è irrilevante **[P]** [4:36](https://youtu.be/H7OsnMLDIMw?t=276), [14:34](https://youtu.be/H7OsnMLDIMw?t=874). Pezzi da accoppiare stampati sulla stessa macchina e nella stessa posizione sul piano soffrono meno di skew e scala **[D]**.
- Se le quote contano, progetta con il ritiro del materiale in mente o compensalo nello slicer; non affidarti alla scala nominale **[D]**.
- Un pezzo di prova per le misure si progetta come sopra (facce piane, smussi sopra e sotto, quote interne ed esterne) **[D]**.

## Esperienza

## Divergenze tra fonti

## Dubbi aperti
- Valori percentuali da Simplify3D 2016 su una sola stampante: punti di partenza, non tarature. Le stampanti attuali con livellamento automatico e profili di fabbrica potrebbero non averne bisogno.
- I valori di ritiro sono di una sola stampante e di un filamento per tipo: vanno rimisurati per ogni filamento.
- Perché X e Y sbaglino in modo diverso non è chiarito (ipotesi della fonte: tensione delle cinghie diversa) **[P]** [13:18](https://youtu.be/H7OsnMLDIMw?t=798).
- Calibrazione di flusso, pressure advance, temperatura e retrazione: in [calibrazione del filamento](calibrazione-filamento.md), per ora da una sola fonte.
