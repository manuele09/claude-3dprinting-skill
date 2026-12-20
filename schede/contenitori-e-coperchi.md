---
argomento: Contenitori e coperchi
sinonimi: [coperchio, tappo, lid, cap, barattolo, scatola con coperchio, contenitore, container, coperchio a pressione, friction fit lid, press fit, tappo a innesto, plug lid, coperchio filettato, threaded lid, screw cap, attacco a baionetta, bayonet, nub and slide, twist lock, quarto di giro, contenitore per elettronica, scatola elettronica, electrical enclosure, electronics box, project box, custodia PCB, standoff, colonnine, distanziali, montaggio PCB, PCB mount, coperchio cedevole, compliant lid, molle laterali, side springs, alette, grip fins, fermo a molla, latch, coperchio universale]
fonti: [7YAylxQFe3k, 9ERY20MRJPo, IZKh6lo9SP4]
regole: [orientamento-e-carichi]
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Contenitori e coperchi

- **Cosa risolve:** chiudere un contenitore stampato con un coperchio che entri facilmente, tenga, duri nel tempo e si stampi in modo affidabile anche in serie, anche con materiale, colore o stampante diversi ([coperchi cedevoli](#coperchi-cedevoli)); progettare una scatola per elettronica che regga il circuito stampato (PCB) e si stampi senza supporti ([sezione apposita](#contenitore-per-elettronica)).
- **Processo:** FDM, senza supporti; pensato per la produzione in serie (migliaia di pezzi).
- **Fonti:** [Slant 3D, "Types of Lids | Design for Mass Production 3D Printing"](../fonti/youtube/7YAylxQFe3k.md): rassegna di quattro tipi di coperchio, da [0:46](https://youtu.be/7YAylxQFe3k?t=46) a [5:06](https://youtu.be/7YAylxQFe3k?t=306).
  [Slant 3D, "Design Custom Electrical Enclosures for Mass Production 3D Printing"](../fonti/youtube/9ERY20MRJPo.md): scatola per PCB, montaggio su colonnine o in una sede, orientamento di stampa; versione finale da [8:11](https://youtu.be/9ERY20MRJPo?t=491) a [11:16](https://youtu.be/9ERY20MRJPo?t=676).
  [Slant 3D, "Design Compliant Lids for Perfect Tolerance Every Time"](../fonti/youtube/IZKh6lo9SP4.md): coperchi a tappo cedevoli (fori di scarico, molle laterali, alette, fermi a molla), da [0:35](https://youtu.be/IZKh6lo9SP4?t=35) a [5:15](https://youtu.be/IZKh6lo9SP4?t=315).
- **Regole richiamate:** [orientamento e carichi](../regole/orientamento-e-carichi.md) (O6 raccordi, O9 nervature senza supporti, O11 spigoli a lama, O16 base su uno spigolo).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## Il pezzo finale

Non c'è un pezzo unico: la fonte confronta quattro modi di chiudere un contenitore cilindrico, tutti mostrati in CAD come contenitore e coperchio separati **[V]** [1:03](https://youtu.be/7YAylxQFe3k?t=63), [2:19](https://youtu.be/7YAylxQFe3k?t=139), [2:51](https://youtu.be/7YAylxQFe3k?t=171), [3:36](https://youtu.be/7YAylxQFe3k?t=216).

1. **A pressione** (friction fit): il coperchio calza sopra il bordo del contenitore **[P]** [0:54](https://youtu.be/7YAylxQFe3k?t=54). È il più comune **[P]** [0:46](https://youtu.be/7YAylxQFe3k?t=46).
2. **A tappo** (plug): il coperchio entra dentro l'apertura invece di calzarla da fuori; valgono le stesse regole del tipo a pressione **[P]** [2:15](https://youtu.be/7YAylxQFe3k?t=135). Nel CAD il tappo ha una flangia che appoggia sul bordo **[V]** [2:19](https://youtu.be/7YAylxQFe3k?t=139).
3. **Filettato**: filetto sull'esterno o sull'interno del contenitore **[P]** [3:24](https://youtu.be/7YAylxQFe3k?t=204); nel CAD è sull'esterno **[V]** [2:51](https://youtu.be/7YAylxQFe3k?t=171).
4. **A perno e canale** (nub and slide, tipo baionetta): un piccolo perno sul contenitore, fuori o dentro, entra in un canale del coperchio; si preme e si gira di **un quarto di giro** **[P]** [3:38](https://youtu.be/7YAylxQFe3k?t=218), [3:46](https://youtu.be/7YAylxQFe3k?t=226). Nel CAD il perno è un cilindretto radiale sull'esterno del contenitore **[V]** [4:57](https://youtu.be/7YAylxQFe3k?t=297).

Indicazione della fonte: gli accoppiamenti per attrito (tipi 1 e 2) sono da evitare quando si può, perché sono a tolleranza stretta e il ritiro del materiale li rende difficili da mettere a punto **[P]** [2:03](https://youtu.be/7YAylxQFe3k?t=123), [2:09](https://youtu.be/7YAylxQFe3k?t=129). Il perno e canale è il più difficile da modellare ma il più comodo per chi lo usa **[P]** [3:28](https://youtu.be/7YAylxQFe3k?t=208), [3:46](https://youtu.be/7YAylxQFe3k?t=226).

## Le feature e il loro motivo

| Feature | Perché | Fonte |
|---|---|---|
| Smussi su tutti gli spigoli del primo strato e raccordi sugli spigoli verticali, sia del coperchio sia del contenitore | I coperchi sono pezzi piccoli: piccole modifiche riducono la probabilità di difetti su migliaia di pezzi, quindi costo e scarti | [P] [0:14](https://youtu.be/7YAylxQFe3k?t=14), [0:18](https://youtu.be/7YAylxQFe3k?t=18), [5:18](https://youtu.be/7YAylxQFe3k?t=318); lo smusso sul primo strato evita la zampa d'elefante [P] [0:51](https://youtu.be/IZKh6lo9SP4?t=51), [0:52](https://youtu.be/IZKh6lo9SP4?t=52) |
| A pressione: un **leggero smusso** d'invito sull'imbocco, invece di un tubo cilindrico su un cilindro | Il coperchio trova subito dove iniziare, entra facilmente e l'utente spinge finché è stretto quanto vuole | [P] [1:07](https://youtu.be/7YAylxQFe3k?t=67) |
| Lo stesso smusso, visto come cono | Quando l'accoppiamento si consuma resta materiale da consumare: si spinge un po' più a fondo. Un accoppiamento cilindrico puro, una volta allentato, è finito | [P] [1:24](https://youtu.be/7YAylxQFe3k?t=84) |
| A pressione: ondulazioni (*ripples*) sulla superficie interna, o una geometria che riduce il contatto | Con strati grossi le righe degli strati delle due parti si incastrano e l'accoppiamento diventa durissimo; meno superficie a contatto lo rende regolabile | [P] [1:45](https://youtu.be/7YAylxQFe3k?t=105), [1:59](https://youtu.be/7YAylxQFe3k?t=119); per il tappo [2:26](https://youtu.be/7YAylxQFe3k?t=146), [1:17](https://youtu.be/IZKh6lo9SP4?t=77), [1:30](https://youtu.be/IZKh6lo9SP4?t=90) |
| A tappo: smusso leggero sull'**esterno del tappo** | Stessa funzione d'invito del tipo a pressione | [P] [2:26](https://youtu.be/7YAylxQFe3k?t=146) |
| Filettato: profilo **triangolare**, idealmente a **45°** | Riduce lo sbalzo: i filetti non colano e l'accoppiamento non diventa troppo stretto | [P] [2:40](https://youtu.be/7YAylxQFe3k?t=160), [2:43](https://youtu.be/7YAylxQFe3k?t=163) |
| Filettato: profilo progettato da sé (una spirale col profilo voluto) invece di un filetto standard, quando si progettano sia coperchio sia contenitore | Si sceglie un profilo stampabile: sbalzi più bassi di 30° dall'orizzontale sono inaffidabili | [P] [2:58](https://youtu.be/7YAylxQFe3k?t=178), [3:02](https://youtu.be/7YAylxQFe3k?t=182) |
| Perno e canale: canale **leggermente inclinato** | Il coperchio si stringe mentre si gira | [P] [4:00](https://youtu.be/7YAylxQFe3k?t=240) |
| Perno e canale: piccoli dentini dentro il canale | Il coperchio si blocca in posizione | [P] [3:58](https://youtu.be/7YAylxQFe3k?t=238) |
| Canale **profondo meno di 2 mm**, oppure con uno **smusso sul lato superiore** | Il tetto del canale è uno sbalzo: su una superficie curva la prima linea sopra il vuoto tende a tirarsi di traverso e cola | [P] [4:08](https://youtu.be/7YAylxQFe3k?t=248), [4:20](https://youtu.be/7YAylxQFe3k?t=260) |
| Ideale: perno e canale a sezione **a cuspide** (piramidale), uno il negativo dell'altro, con fianchi molto inclinati | Nessuno sbalzo critico; costa più tempo di modellazione | [P] [4:28](https://youtu.be/7YAylxQFe3k?t=268), [4:36](https://youtu.be/7YAylxQFe3k?t=276) |
| Perno **più piccolo possibile** e con la massima protezione dallo sbalzo (per esempio faccia inferiore smussata [D]) | Altrimenti servono supporti dalla base fino al perno, e il perno può comunque colare | [P] [4:47](https://youtu.be/7YAylxQFe3k?t=287), [4:51](https://youtu.be/7YAylxQFe3k?t=291) |
| Nel canale nessuno sbalzo orizzontale | Stesso motivo: uno sbalzo orizzontale cola o richiede supporti [D] | [P] [5:03](https://youtu.be/7YAylxQFe3k?t=303) |

## Ricetta parametrica

Il video mostra i modelli finiti ma non la loro costruzione né misure: la ricetta è una ricostruzione **[D]**.

**Parametri di input:** diametro interno utile e altezza del contenitore, tipo di chiusura, quante aperture deve reggere · materiale · processo `h`, `w`, `n`.

**Proporzioni indicative [D]:**
- parete del contenitore e del coperchio: almeno `n·w`; dove passa un filetto o un canale, la parete residua sotto il fondo del filetto o del canale resta almeno `n·w`;
- smusso d'invito (pressione e tappo): pochi decimi di millimetro in radiale, distribuiti su una lunghezza molto maggiore, cioè un cono di pochi gradi; il gioco nominale al fondo dello smusso si trova con un provino, perché dipende da materiale, `h` e ritiro;
- filetto: passo almeno `4·h`, fianchi a 45° (angolo tra i fianchi 90°), cresta e fondo troncati per almeno `w`;
- canale del perno e canale: profondità radiale entro 2 mm come dice la fonte; perno con la faccia inferiore smussata a 45°.

**Passi [D]:**
1. Orienta entrambi i pezzi come si stampano: contenitore con il fondo sul piatto, coperchio con la faccia superiore sul piatto. Così le superfici d'accoppiamento sono verticali e le feature (filetto, perno, canale) sono gli unici sbalzi.
2. Modella il corpo del contenitore; smussa gli spigoli del primo strato e raccorda quelli verticali.
3. Modella la chiusura scelta:
   - pressione o tappo: superficie d'accoppiamento leggermente conica (smusso d'invito lungo), ondulazioni verticali sulla faccia interna se il materiale o `h` rendono l'accoppiamento troppo duro;
   - filettato: spirale con profilo triangolare a 45° sul contenitore e il suo negativo con gioco nel coperchio;
   - perno e canale: perno radiale smussato sotto; nel coperchio un canale a L (tratto assiale d'ingresso + tratto circonferenziale di un quarto di giro), inclinato se deve stringere, con un dentino d'arresto prima della fine.
4. Coperchio: smussa il primo strato (la faccia superiore, che sta sul piatto), raccorda gli spigoli verticali.

**Verifiche prima dell'STL:**
- `cad model dfm` con il processo FDM: nessuno sbalzo sotto i 45° salvo il tetto del canale entro i limiti detti sopra;
- nessuno spigolo a lama dove gli smussi incontrano le pareti ([O11](../regole/orientamento-e-carichi.md));
- per gli accoppiamenti per attrito, stampa un provino (un anello del contenitore e uno del coperchio) prima del pezzo intero.

## Varianti

- **Chiusura dall'esterno o dall'interno.** Pressione e filetto possono stare fuori (coperchio che calza) o dentro (tappo, filetto interno al collo) **[P]** [2:15](https://youtu.be/7YAylxQFe3k?t=135), [3:24](https://youtu.be/7YAylxQFe3k?t=204); lo stesso il perno **[P]** [3:38](https://youtu.be/7YAylxQFe3k?t=218).
- **Quale scegliere [D]:** perno e canale se il coperchio si apre spesso e serve un'apertura rapida; filetto se deve stringere e tenere bene; pressione o tappo solo per chiusure semplici, dopo un provino di tolleranza.

## Coperchi cedevoli

Un'altra strada rispetto al gioco tarato: il ritiro cambia con il materiale e perfino con il colore, oltre che con stampante, impostazioni, infill, ugello e risoluzione, quindi un accoppiamento rigido tarato su una combinazione non tiene sulle altre **[P]** [0:20](https://youtu.be/IZKh6lo9SP4?t=20), [5:25](https://youtu.be/IZKh6lo9SP4?t=325). Si progetta invece una parte che cede, così il coperchio entra e tiene con qualunque stampante, materiale e slicer **[P]** [0:38](https://youtu.be/IZKh6lo9SP4?t=38), [5:34](https://youtu.be/IZKh6lo9SP4?t=334); serve soprattutto per file che stamperanno altri e per la serie **[P]** [5:47](https://youtu.be/IZKh6lo9SP4?t=347).

**I pezzi.** Coperchi squadrati a tappo: una piastra con flangia e una parete che entra nella scatola **[V]** [2:33](https://youtu.be/IZKh6lo9SP4?t=153), [3:31](https://youtu.be/IZKh6lo9SP4?t=211). Quattro gradi crescenti di cedevolezza, ognuno sulla parete del tappo:

1. **Tappo con meno contatto:** fori nella parete lungo il perimetro, fino a pochi punti di contatto **[P]** [1:17](https://youtu.be/IZKh6lo9SP4?t=77), [1:36](https://youtu.be/IZKh6lo9SP4?t=96); [V] [1:20](https://youtu.be/IZKh6lo9SP4?t=80). Il tappo pieno resta per le chiusure permanenti **[P]** [1:45](https://youtu.be/IZKh6lo9SP4?t=105).
2. **Molle laterali:** tratti della parete staccati da una fessura, che flettono verso l'interno, con un dentino sporgente **[P]** [2:04](https://youtu.be/IZKh6lo9SP4?t=124), [2:35](https://youtu.be/IZKh6lo9SP4?t=155); [V] [2:33](https://youtu.be/IZKh6lo9SP4?t=153), [2:46](https://youtu.be/IZKh6lo9SP4?t=166).
3. **Alette (grip fins):** lamelle sottili e fitte su tutto il perimetro, con ingombro esterno più grande del foro della scatola **[P]** [3:01](https://youtu.be/IZKh6lo9SP4?t=181), [3:07](https://youtu.be/IZKh6lo9SP4?t=187); [V] [3:26](https://youtu.be/IZKh6lo9SP4?t=206), [3:31](https://youtu.be/IZKh6lo9SP4?t=211).
4. **Fermi interni a molla:** un piccolo blocco sporge dalla parete ed è spinto da una molla ricavata dentro il coperchio **[P]** [4:20](https://youtu.be/IZKh6lo9SP4?t=260), [4:25](https://youtu.be/IZKh6lo9SP4?t=265); la molla è a serpentina nell'anteprima dello slicer [V] [4:20](https://youtu.be/IZKh6lo9SP4?t=260).

| Feature | Perché | Fonte |
|---|---|---|
| Tappo pieno: tanta superficie a contatto | Ogni deviazione lavora su tutta la superficie, e gli strati delle due parti si incastrano | [P] [1:07](https://youtu.be/IZKh6lo9SP4?t=67), [1:30](https://youtu.be/IZKh6lo9SP4?t=90) |
| Fori nella parete, o pochi punti di contatto | Meno interferenza e niente strati che si incastrano: si può fare un accoppiamento più stretto che resta facile da aprire | [P] [1:17](https://youtu.be/IZKh6lo9SP4?t=77), [1:30](https://youtu.be/IZKh6lo9SP4?t=90), [1:36](https://youtu.be/IZKh6lo9SP4?t=96) |
| Tappo pieno solo se la chiusura dev'essere permanente | Le versioni piene non cambiano dimensione e non hanno flessibilità: non assorbono la differenza di tolleranza | [P] [1:45](https://youtu.be/IZKh6lo9SP4?t=105) |
| Molle **nel piano degli strati**, non attraverso gli strati | Una molla perpendicolare agli strati si spezza lungo uno strato; nel piano è flessibile e resta rigida | [P] [2:04](https://youtu.be/IZKh6lo9SP4?t=124), [2:13](https://youtu.be/IZKh6lo9SP4?t=133), [2:18](https://youtu.be/IZKh6lo9SP4?t=138) |
| Molla più spessa per un accoppiamento più stretto, più sottile per uno più morbido | Si regola quanto stringe: da molto stretto a morbido | [P] [2:29](https://youtu.be/IZKh6lo9SP4?t=149) |
| Dentino sulla molla, che entra in un incavo della scatola o preme sulla parete | Scatto netto; il coperchio va bene anche con tolleranze grossolane | [P] [2:35](https://youtu.be/IZKh6lo9SP4?t=155), [2:46](https://youtu.be/IZKh6lo9SP4?t=166) |
| Alette su tutto il perimetro invece di poche molle | Ridondanza: una molla si può rompere; accoppiamento stretto ma ancora estraibile senza fare leva | [P] [2:59](https://youtu.be/IZKh6lo9SP4?t=179), [3:18](https://youtu.be/IZKh6lo9SP4?t=198) |
| Alette più lunghe = più morbide; spessore regolabile come le molle | Stessa logica delle molle | [P] [3:23](https://youtu.be/IZKh6lo9SP4?t=203) |
| **Gioco di 0.3 mm** tra il fondo delle alette e il fondo del pezzo, ottenuto con un taglio | Le alette devono essere libere di flettere, non saldate alla piastra | [P] [3:35](https://youtu.be/IZKh6lo9SP4?t=215), [3:39](https://youtu.be/IZKh6lo9SP4?t=219); [V] [3:40](https://youtu.be/IZKh6lo9SP4?t=220) |
| Fermi interni a molla | Le alette flettono poco; un fermo a molla ha una corsa di quasi 2 mm e si regola per un accoppiamento uniforme | [P] [3:55](https://youtu.be/IZKh6lo9SP4?t=235), [4:56](https://youtu.be/IZKh6lo9SP4?t=296) |
| Fermi: curare il ponte sopra il blocco | Un ponte che cola blocca il fermo nella sua sede | [P] [4:45](https://youtu.be/IZKh6lo9SP4?t=285), [4:47](https://youtu.be/IZKh6lo9SP4?t=287) |
| Nella scatola, incavi o canaletti dove i fermi scattano | Il fermo ha un posto dove andare: il coperchio si chiude sempre allo stesso modo | [P] [5:05](https://youtu.be/IZKh6lo9SP4?t=305), [5:09](https://youtu.be/IZKh6lo9SP4?t=309) |

**Ricetta [D]** (il video mostra i pezzi e qualche schermata CAD, senza misure salvo il gioco sotto le alette):
1. Coperchio stampato con la piastra sul piatto, la parete del tappo verso l'alto: molle, alette e molle dei fermi flettono così nel piano degli strati, come chiede la fonte.
2. Molle laterali: fessura passante parallela alla piastra, che stacca un tratto di parete lungo almeno `10·` il suo spessore; spessore della molla `2·w`–`3·w`; dentino di qualche decimo di mm a metà o in punta, smussato a 45° sopra e sotto.
3. Alette: lamelle spesse `1·w`–`2·w`, inclinate rispetto alla parete perché pieghino tutte nello stesso verso; ingombro esterno qualche decimo più grande del foro; sotto le alette un taglio di 0.3 mm (circa uno strato, da ricontrollare con la propria `h`) che le separa dalla flangia.
4. Fermi a molla: blocco smussato in entrata, molla a serpentina nel piano degli strati; ponte sopra il blocco corto e con gioco verticale di almeno uno strato; incavo corrispondente nella scatola.
5. Provino: una striscia di parete della scatola e un tratto di tappo con la feature, stampati nei materiali previsti.

## Contenitore per elettronica

Scatola aperta (il coperchio non è trattato dalla fonte) con un PCB avvitato sulla parete di fondo. La fonte parte da un punto: queste scatole vanno progettate per la stampa, non copiate da quelle per lo stampaggio a iniezione **[P]** [0:48](https://youtu.be/9ERY20MRJPo?t=48). Il vantaggio della stampa è la scatola su misura: forma esterna libera, fori e scritte esattamente dove servono **[P]** [0:25](https://youtu.be/9ERY20MRJPo?t=25), [0:31](https://youtu.be/9ERY20MRJPo?t=31); il disegno si aggiorna quando cambia il PCB, cosa costosa con uno stampo **[P]** [11:31](https://youtu.be/9ERY20MRJPo?t=691).

**Il pezzo finale.** Scatola con i quattro spigoli esterni paralleli all'apertura smussati il più possibile e gli spigoli interni raccordati **[P]** [4:55](https://youtu.be/9ERY20MRJPo?t=295), [5:21](https://youtu.be/9ERY20MRJPo?t=321), [5:38](https://youtu.be/9ERY20MRJPo?t=338). Si stampa **in piedi su uno degli smussi**, ruotata di 45° come un rombo: apertura e fondo verticali, nessuna faccia grande sul piatto **[P]** [8:49](https://youtu.be/9ERY20MRJPo?t=529); [V] [9:50](https://youtu.be/9ERY20MRJPo?t=590). Due modi di montare il PCB:

1. **Colonnine (standoff) spesse con smusso alla base**, con eventuale nervatura orientata verso il basso nella direzione di stampa **[P]** [1:25](https://youtu.be/9ERY20MRJPo?t=85), [2:11](https://youtu.be/9ERY20MRJPo?t=131), [9:34](https://youtu.be/9ERY20MRJPo?t=574); [V] [3:50](https://youtu.be/9ERY20MRJPo?t=230).
2. **Sede incassata (inset):** nel fondo, reso spesso, una tasca che segue il contorno dei piedini saldati del PCB, profonda quanto il piedino più alto; il PCB appoggia in piano sul fondo e le viti vanno nella parete piena attorno alla tasca **[P]** [6:12](https://youtu.be/9ERY20MRJPo?t=372), [7:20](https://youtu.be/9ERY20MRJPo?t=440), [7:55](https://youtu.be/9ERY20MRJPo?t=475), [11:07](https://youtu.be/9ERY20MRJPo?t=667); [V] [7:35](https://youtu.be/9ERY20MRJPo?t=455). È la soluzione che la fonte preferisce: niente feature che si rompono, PCB centrato da solo **[P]** [7:42](https://youtu.be/9ERY20MRJPo?t=462), [10:55](https://youtu.be/9ERY20MRJPo?t=655).

| Feature | Perché | Fonte |
|---|---|---|
| Colonnine **il più spesse possibile**, fino a dove iniziano le saldature sul retro del PCB | Più materiale = più robuste: non si spezzano se un tecnico forza la vite o il cacciavite, senza bisogno di supporti | [P] [1:25](https://youtu.be/9ERY20MRJPo?t=85), [1:34](https://youtu.be/9ERY20MRJPo?t=94), [2:00](https://youtu.be/9ERY20MRJPo?t=120) |
| Alla base delle colonnine uno **smusso, non un raccordo** | Lo smusso sale senza tratti orizzontali ([D] a 45° in ogni direzione): la scatola si stampa in qualsiasi orientamento senza supporti e la colonnina non si stacca. Il raccordo finisce orizzontale e diventa uno sbalzo se la scatola è stampata sul fianco | [P] [2:11](https://youtu.be/9ERY20MRJPo?t=131), [2:27](https://youtu.be/9ERY20MRJPo?t=147), [3:08](https://youtu.be/9ERY20MRJPo?t=188), [8:52](https://youtu.be/9ERY20MRJPo?t=532) |
| Il materiale in più costa poco | Dentro c'è solo infill: si aggiunge circa un grammo | [P] [2:36](https://youtu.be/9ERY20MRJPo?t=156) |
| In alternativa allo smusso, una **nervatura** sotto la colonnina, fino al fondo o alla parete esterna, terminata con uno smusso | Sostiene la colonnina nella direzione di stampa e la irrigidisce; va orientata verso il piatto, altrimenti non aiuta | [P] [3:21](https://youtu.be/9ERY20MRJPo?t=201), [3:46](https://youtu.be/9ERY20MRJPo?t=226), [9:34](https://youtu.be/9ERY20MRJPo?t=574) |
| Foro della colonnina per vite autofilettante o per inserto a caldo | Si sceglie in base all'applicazione; le misure per l'inserto le dà chi lo fornisce | [P] [2:52](https://youtu.be/9ERY20MRJPo?t=172), [3:01](https://youtu.be/9ERY20MRJPo?t=181) |
| Regola generale: dove si può aggiungere volume, aggiungerlo | Più robustezza e meno sbalzi, quindi migliore stampabilità | [P] [4:04](https://youtu.be/9ERY20MRJPo?t=244) |
| Sede incassata: **poche isole**, un unico contorno che inviluppa tutti i piedini invece di tante tasche | Meno feature separate | [P] [6:19](https://youtu.be/9ERY20MRJPo?t=379) |
| Sede incassata: eventuali nervature dentro la tasca | Il PCB è sostenuto su tutta la superficie, utile con vibrazioni | [P] [7:35](https://youtu.be/9ERY20MRJPo?t=455) |
| Sede incassata: il bordo della tasca fa da riferimento | I piedini si allineano al bordo e portano il PCB in posizione: le viti si montano facilmente | [P] [10:55](https://youtu.be/9ERY20MRJPo?t=655) |
| Sede incassata: fondo spesso; se si può, un foro per spingere fuori il PCB | Lo spessore serve a contenere la tasca; il foro aiuta lo smontaggio | [P] [11:07](https://youtu.be/9ERY20MRJPo?t=667), [11:17](https://youtu.be/9ERY20MRJPo?t=677) |
| Spigoli esterni paralleli all'apertura smussati **il più grandi possibile** | Diventano la base della stampa a rombo; l'angolo sottile che resta è comunque robusto | [P] [4:55](https://youtu.be/9ERY20MRJPo?t=295), [5:01](https://youtu.be/9ERY20MRJPo?t=301) |
| Nessuno spigolo vivo all'interno: raccordi il più grandi possibile, compatibilmente con l'ingombro del PCB | Stessa logica di O6 | [P] [5:21](https://youtu.be/9ERY20MRJPo?t=321), [5:38](https://youtu.be/9ERY20MRJPo?t=338) |
| Orientamento: **non** sul fondo largo | Costa molto di più e non dà vantaggi; la grande superficie a contatto ostacola l'espulsione automatica del pezzo dal piatto e può causare difetti; le colonnine sporgono in verticale e si possono spezzare | [P] [4:34](https://youtu.be/9ERY20MRJPo?t=274), [8:25](https://youtu.be/9ERY20MRJPo?t=505), [8:30](https://youtu.be/9ERY20MRJPo?t=510) |
| Orientamento: non su una parete laterale piatta | Va meglio del fondo, ma la parete a contatto col piatto può incollarsi e il suo aspetto si vede: ridurre le facce sul piatto | [P] [4:41](https://youtu.be/9ERY20MRJPo?t=281), [4:48](https://youtu.be/9ERY20MRJPo?t=288), [8:45](https://youtu.be/9ERY20MRJPo?t=525) |
| Orientamento: a rombo sullo smusso, simmetrico | Nessuno sbalzo diretto, nessun supporto interno da togliere e buttare; le pareti esterne vengono pulite, solo lo smusso d'appoggio ha un aspetto diverso | [P] [8:52](https://youtu.be/9ERY20MRJPo?t=532), [9:17](https://youtu.be/9ERY20MRJPo?t=557), [9:45](https://youtu.be/9ERY20MRJPo?t=585) |
| Non inclinare il bordo inferiore per farlo appoggiare (scatola sbilanciata) | Il baricentro esce dalla base e il pezzo può staccarsi dal piatto: meglio tutto simmetrico | [P] [10:09](https://youtu.be/9ERY20MRJPo?t=609) |
| Materiali ESD per l'elettronica | Disponibili in FDM, quasi sempre più economici di uno stampo | [P] [11:25](https://youtu.be/9ERY20MRJPo?t=685) |

**Ricetta [D]** (il video mostra la modellazione per sommi capi, senza misure utili):
1. Ingombro del PCB + gioco → corpo della scatola, pareti ≥ `n·w`; smussa a 45° i quattro spigoli paralleli all'apertura, con lato dello smusso ≥ `4·w` perché sia una base stabile, e raccorda gli spigoli interni.
2. Colonnine: diametro massimo compatibile con le saldature; cono a 45° alla base, oppure nervatura sul lato che sarà in basso nella stampa a rombo (cioè verso lo smusso d'appoggio); foro per autofilettante o per inserto (vedi le schede su viti e inserti, quando ci saranno).
3. Sede incassata: fondo spesso almeno profondità della tasca + `n·w`; tasca a contorno unico attorno ai piedini, profonda quanto il piedino più alto più un gioco; fori delle viti nella zona piena attorno.
4. Verifica: `cad model dfm` con la scatola già ruotata a rombo sullo smusso; nessuno sbalzo sotto i 45° nelle colonnine e nella tasca.

Dati della fonte: nello slicer (Cura, strato 0.3, infill 15 %) la versione a sede incassata richiede un po' meno tempo e materiale di quella a colonnine **[P]** [10:25](https://youtu.be/9ERY20MRJPo?t=625), [10:41](https://youtu.be/9ERY20MRJPo?t=641); [V] [10:55](https://youtu.be/9ERY20MRJPo?t=655). Non è una prova misurata: il guadagno è piccolo, il vantaggio vero è il montaggio.

## Esperienza

## Divergenze tra fonti

- **Orientamento del contenitore.** Per i coperchi cilindrici la ricetta [D] stampa il contenitore sul fondo; per la scatola elettronica la fonte sconsiglia il fondo largo sul piatto e stampa a rombo su uno smusso **[P]** [4:34](https://youtu.be/9ERY20MRJPo?t=274), [8:49](https://youtu.be/9ERY20MRJPo?t=529). [D] Non sono in contrasto: il fondo piccolo e tondo di un barattolo non dà i problemi di una scatola larga con colonnine; per scatole grandi e piatte vale la stampa a rombo.

- **Accoppiamenti per attrito.** Una fonte li sconsiglia per il ritiro **[P]** [2:03](https://youtu.be/7YAylxQFe3k?t=123); l'altra li tiene ma li rende cedevoli, così il ritiro non conta più **[P]** [0:38](https://youtu.be/IZKh6lo9SP4?t=38), [5:25](https://youtu.be/IZKh6lo9SP4?t=325). [D] Non sono in contrasto: il tappo pieno a pressione è da evitare, il tappo cedevole no.

## Dubbi aperti
- Le fonti non danno giochi né misure degli smussi d'invito: vanno trovati con un provino e sono da cercare quando si studierà l'argomento tolleranze e accoppiamenti. I coperchi cedevoli aggirano il problema.
- Coperchi cedevoli: nessuna misura di spessore e lunghezza di molle, alette e fermi; il gioco di 0.3 mm sotto le alette è detto senza `h` di riferimento.
- "Ripples" non è mostrato chiaramente nel CAD: forma e passo delle ondulazioni sono da definire **[D]**.
- Il limite di 2 mm per la profondità del canale è detto senza riferimento a ugello, `h` o diametro del contenitore.
