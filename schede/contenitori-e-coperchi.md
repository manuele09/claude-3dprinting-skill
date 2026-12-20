---
argomento: Contenitori e coperchi
sinonimi: [coperchio, tappo, lid, cap, barattolo, scatola con coperchio, contenitore, container, coperchio a pressione, friction fit lid, press fit, tappo a innesto, plug lid, coperchio filettato, threaded lid, screw cap, attacco a baionetta, bayonet, nub and slide, twist lock, quarto di giro]
fonti: [7YAylxQFe3k]
regole: [orientamento-e-carichi]
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Contenitori e coperchi

- **Cosa risolve:** chiudere un contenitore stampato con un coperchio che entri facilmente, tenga, duri nel tempo e si stampi in modo affidabile anche in serie.
- **Processo:** FDM, senza supporti; pensato per la produzione in serie (migliaia di pezzi).
- **Fonti:** [Slant 3D, "Types of Lids | Design for Mass Production 3D Printing"](../fonti/youtube/7YAylxQFe3k.md): rassegna di quattro tipi di coperchio, da [0:46](https://youtu.be/7YAylxQFe3k?t=46) a [5:06](https://youtu.be/7YAylxQFe3k?t=306).
- **Regole richiamate:** [orientamento e carichi](../regole/orientamento-e-carichi.md) (O6 raccordi, O11 spigoli a lama).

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
| Smussi su tutti gli spigoli del primo strato e raccordi sugli spigoli verticali, sia del coperchio sia del contenitore | I coperchi sono pezzi piccoli: piccole modifiche riducono la probabilità di difetti su migliaia di pezzi, quindi costo e scarti | [P] [0:14](https://youtu.be/7YAylxQFe3k?t=14), [0:18](https://youtu.be/7YAylxQFe3k?t=18), [5:18](https://youtu.be/7YAylxQFe3k?t=318) |
| A pressione: un **leggero smusso** d'invito sull'imbocco, invece di un tubo cilindrico su un cilindro | Il coperchio trova subito dove iniziare, entra facilmente e l'utente spinge finché è stretto quanto vuole | [P] [1:07](https://youtu.be/7YAylxQFe3k?t=67) |
| Lo stesso smusso, visto come cono | Quando l'accoppiamento si consuma resta materiale da consumare: si spinge un po' più a fondo. Un accoppiamento cilindrico puro, una volta allentato, è finito | [P] [1:24](https://youtu.be/7YAylxQFe3k?t=84) |
| A pressione: ondulazioni (*ripples*) sulla superficie interna, o una geometria che riduce il contatto | Con strati grossi le righe degli strati delle due parti si incastrano e l'accoppiamento diventa durissimo; meno superficie a contatto lo rende regolabile | [P] [1:45](https://youtu.be/7YAylxQFe3k?t=105), [1:59](https://youtu.be/7YAylxQFe3k?t=119); per il tappo [2:26](https://youtu.be/7YAylxQFe3k?t=146) |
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

## Esperienza

## Divergenze tra fonti

## Dubbi aperti
- La fonte non dà giochi né misure degli smussi d'invito: vanno trovati con un provino e sono da cercare quando si studierà l'argomento tolleranze e accoppiamenti.
- "Ripples" non è mostrato chiaramente nel CAD: forma e passo delle ondulazioni sono da definire **[D]**.
- Il limite di 2 mm per la profondità del canale è detto senza riferimento a ugello, `h` o diametro del contenitore.
