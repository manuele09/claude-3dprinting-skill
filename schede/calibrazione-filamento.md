---
argomento: Calibrazione del filamento
sinonimi: [calibrazione del filamento, filament calibration, profilo del filamento, filament profile, torre di temperatura, temperature tower, temperatura ugello, nozzle temperature, flusso volumetrico massimo, max volumetric speed, max flow rate, MVS, pressure advance, linear advance, fattore K, K-value, PA pattern, PA tower, adaptive pressure advance, pressure advance adattivo, flow ratio, flow rate, extrusion multiplier, moltiplicatore di estrusione, sovraestrusione, sottoestrusione, over extrusion, under extrusion, YOLO flow test, retrazione, retraction length, retraction distance, retraction test, stringing, OrcaSlicer calibration]
fonti: [gVU5If1VsAM]
regole: []
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Calibrazione del filamento

Parte della [calibrazione](calibrazione.md), che copre primo strato e precisione dimensionale; il profilo del filamento va tarato **prima** della precisione dimensionale.

- **Cosa risolve:** trovare per ogni filamento (su una data stampante, ugello ed estrusore) temperatura, flusso volumetrico massimo, pressure advance, flow ratio e retrazione, per avere linee uniformi, spigoli netti, superfici senza vuoti e la massima velocità senza difetti.
- **Slicer:** prove nel menu *Calibration* di OrcaSlicer (se non si vede: impostazioni avanzate o *develop mode* nelle preferenze); i valori trovati valgono in ogni slicer, con nomi diversi **[P]** [0:20](https://youtu.be/gVU5If1VsAM?t=20), [0:28](https://youtu.be/gVU5If1VsAM?t=28), [18:42](https://youtu.be/gVU5If1VsAM?t=1122). Nomi in OrcaSlicer: *Nozzle temperature*, *Max volumetric speed*, *Pressure advance* / *Adaptive pressure advance*, *Flow ratio*, *Retraction length* (scheda *Setting overrides* del filamento); in Bambu Studio il PA è il *factor K* (Calibration → Manage results) **[P]** [10:08](https://youtu.be/gVU5If1VsAM?t=608); in PrusaSlicer *Extrusion multiplier* e *Max volumetric speed* nel filamento, pressure/linear advance nel G-code di inizio o nel firmware; in Cura *Flow* e *Retraction distance* **[D]**.
- **Fonti:** [Factorian Designs, "Filament Calibration Masterclass – 95% do it wrong!"](../fonti/youtube/gVU5If1VsAM.md): temperatura 1:55–4:14, flusso massimo 4:14–6:46, pressure advance 7:23–12:58, flow ratio 12:58–15:07, retrazione 15:07–16:48, prima/dopo 16:48–18:34 (OrcaSlicer, stampante Bambu Lab, 2026).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## In breve

1. **Filamento asciutto** prima di ogni prova **[P]** [1:39](https://youtu.be/gVU5If1VsAM?t=99).
2. Le prove si fanno **nell'ordine**, perché ogni impostazione influenza le successive: temperatura → flusso volumetrico massimo → pressure advance → flow ratio → retrazione **[P]** [1:19](https://youtu.be/gVU5If1VsAM?t=79). Se si vuole fare il minimo, **pressure advance e flow ratio** sono le essenziali **[P]** [1:22](https://youtu.be/gVU5If1VsAM?t=82).
3. Ogni prova in un progetto a sé; il valore trovato si scrive in un **progetto nuovo**, senza salvare il progetto di prova, così nessuna impostazione della prova finisce nel profilo; profilo salvato con un nome legato a quel filamento **[P]** [3:52](https://youtu.be/gVU5If1VsAM?t=232).
4. Il **pressure advance** si calibra alla velocità e accelerazione che si useranno davvero (di solito quelle della parete esterna, se il flusso massimo le consente) **[P]** [8:22](https://youtu.be/gVU5If1VsAM?t=502).
5. Una volta per filamento; poi le **calibrazioni automatiche** della stampante vanno lasciate **spente** **[P]** [19:01](https://youtu.be/gVU5If1VsAM?t=1141).
6. I risultati dipendono da macchina, ugello ed estrusore: **non copiare valori trovati online** **[P]** [18:38](https://youtu.be/gVU5If1VsAM?t=1118), [18:42](https://youtu.be/gVU5If1VsAM?t=1122).

## Impostazioni

| Parametro | Regola o valore indicativo | Effetto | Compromesso | Fonte |
|---|---|---|---|---|
| Temperatura ugello | dalla torre di temperatura; senza prova, metà dell'intervallo del produttore; a parità di risultato, la **più alta** dell'intervallo buono | più alta: sbalzi migliori, più adesione tra strati, pezzi più resistenti, più flusso massimo | più alta: più stringing, ponti e piccoli dettagli peggiori | [P] [1:55](https://youtu.be/gVU5If1VsAM?t=115), [3:10](https://youtu.be/gVU5If1VsAM?t=190), [3:16](https://youtu.be/gVU5If1VsAM?t=196), [3:38](https://youtu.be/gVU5If1VsAM?t=218), [3:50](https://youtu.be/gVU5If1VsAM?t=230) |
| Flusso volumetrico massimo (mm³/s) | flusso al primo difetto della prova, **meno 10–20 %** | è il vero limite di velocità: la stampante rallenta ogni movimento che lo supererebbe | troppo alto: difetti, ugello che si intasa; dipende molto da ugello e materiale | [P] [4:15](https://youtu.be/gVU5If1VsAM?t=255), [4:25](https://youtu.be/gVU5If1VsAM?t=265), [5:00](https://youtu.be/gVU5If1VsAM?t=300), [6:20](https://youtu.be/gVU5If1VsAM?t=380) |
| Pressure advance (K) | dalla prova *PA pattern* alla velocità e accelerazione della parete esterna; si può scegliere un valore tra due righe | regola la pressione nell'ugello in accelerazione e frenata: linea uniforme, niente sottoestrusione né grumi, spigoli netti | il valore è giusto per **un solo flusso e una sola accelerazione**; più ci si allontana, peggio va | [P] [7:23](https://youtu.be/gVU5If1VsAM?t=443), [9:34](https://youtu.be/gVU5If1VsAM?t=574), [10:17](https://youtu.be/gVU5If1VsAM?t=617) |
| Velocità e accelerazioni del profilo | tutte uguali a quelle della prova PA, tranne gli strati superiori | il K calibrato vale ovunque | pezzi piccoli e sbalzi rallentano comunque (raffreddamento) e usano un K sbagliato | [P] [10:35](https://youtu.be/gVU5If1VsAM?t=635), [10:52](https://youtu.be/gVU5If1VsAM?t=652) |
| Pressure advance adattivo | coppie (PA, flusso, accelerazione) da più prove: velocità bassa, massima e almeno una intermedia, per le accelerazioni di parete esterna e strati superiori | K giusto in ogni situazione | solo stampanti con Klipper; sulle Bambu Lab (prova dell'autore) dà artefatti | [P] [11:16](https://youtu.be/gVU5If1VsAM?t=676), [11:29](https://youtu.be/gVU5If1VsAM?t=689), [11:43](https://youtu.be/gVU5If1VsAM?t=703), [12:48](https://youtu.be/gVU5If1VsAM?t=768) |
| PA sui ponti | metà del PA più basso, se il modello adattivo funziona bene | — | — | [P] [12:26](https://youtu.be/gVU5If1VsAM?t=746) |
| Flow ratio | dalla prova *YOLO* di Orca: il campione con superficie liscia e nessuna fessura tra le linee | linea della larghezza giusta: alto = linee troppo spesse (sovraestrusione), basso = troppo sottili (fessure) | è il parametro che più cambia l'aspetto di pareti e superfici superiori | [P] [13:10](https://youtu.be/gVU5If1VsAM?t=790), [14:14](https://youtu.be/gVU5If1VsAM?t=854), [17:09](https://youtu.be/gVU5If1VsAM?t=1029) |
| Lunghezza di retrazione | il primo anello della torre senza fili né grumi e con la cucitura pulita; **bassa ma mai zero** | inizio e fine delle linee puliti | troppo alta: peggiora alcuni filamenti e fa piccoli fori nella parete esterna, simili al filamento umido | [P] [15:41](https://youtu.be/gVU5If1VsAM?t=941), [16:01](https://youtu.be/gVU5If1VsAM?t=961), [16:06](https://youtu.be/gVU5If1VsAM?t=966) |

- Filamenti flessibili (TPU): flusso massimo spesso **più basso** del predefinito, PA anche fino a ~0,5 **[P]** [4:50](https://youtu.be/gVU5If1VsAM?t=290), [8:13](https://youtu.be/gVU5If1VsAM?t=493).
- Il flusso (mm³/s) dipende soprattutto da velocità, altezza strato e larghezza linea **[P]** [11:04](https://youtu.be/gVU5If1VsAM?t=664): flusso = velocità × h × w circa **[D]**.

## Procedura (calibrazione o diagnosi)

Prove di OrcaSlicer, con stampante, profilo di stampa e preset del filamento giusti (o il generico del tipo) **[P]** [0:30](https://youtu.be/gVU5If1VsAM?t=30):

1. **Temperatura.** Torre di temperatura (+5 °C per segmento) **[P]** [2:24](https://youtu.be/gVU5If1VsAM?t=144). Con luce radente guarda pareti, stringing, coni di dettaglio, ponti e, di lato, sbalzi; scegli la miglior combinazione di sbalzi, poco stringing e pareti pulite; i ponti si sistemano con altre impostazioni **[P]** [2:49](https://youtu.be/gVU5If1VsAM?t=169), [3:29](https://youtu.be/gVU5If1VsAM?t=209).
2. **Flusso volumetrico massimo.** Prova *Max flow rate* con i valori predefiniti (più bassi per il TPU; non esagerare in alto, meglio una seconda prova) **[P]** [4:50](https://youtu.be/gVU5If1VsAM?t=290), [5:00](https://youtu.be/gVU5If1VsAM?t=300). Cerca il **primo strato con difetti**, anche sugli angoli arrotondati; un cambio di lucentezza della superficie segna il limite (degrado del materiale); per i flessibili guarda soprattutto gli angoli arrotondati **[P]** [5:10](https://youtu.be/gVU5If1VsAM?t=310), [5:32](https://youtu.be/gVU5If1VsAM?t=332), [5:40](https://youtu.be/gVU5If1VsAM?t=340). Misura l'altezza del primo difetto, porta l'anteprima a quell'altezza in vista *flusso* e leggi il valore; togli 10–20 % **[P]** [5:42](https://youtu.be/gVU5If1VsAM?t=342), [6:20](https://youtu.be/gVU5If1VsAM?t=380).
3. **Pressure advance.** Prova *PA pattern* (la *PA tower* è difficile da leggere, la *PA line* dipende dal piano) **[P]** [7:49](https://youtu.be/gVU5If1VsAM?t=469), [7:59](https://youtu.be/gVU5If1VsAM?t=479). Velocità e accelerazione della parete esterna; se il flusso massimo non permette di raggiungerla, usa la velocità reale letta nell'anteprima (vista *velocità*) di un pezzo grande **[P]** [8:22](https://youtu.be/gVU5If1VsAM?t=502), [8:41](https://youtu.be/gVU5If1VsAM?t=521). PA automatico della stampante spento **[P]** [9:08](https://youtu.be/gVU5If1VsAM?t=548). Scegli lo spigolo **senza fessure e ancora vivo** e leggi il valore sulla sua riga **[P][V]** [9:25](https://youtu.be/gVU5If1VsAM?t=565).
4. **Flow ratio.** Prova *YOLO* (o la versione fine), calibrazioni automatiche di flusso spente **[P]** [13:20](https://youtu.be/gVU5If1VsAM?t=800), [13:52](https://youtu.be/gVU5If1VsAM?t=832). Scegli il campione liscio e senza fessure (un leggero anello è accettabile), anche a metà tra due; il valore si somma al flow ratio di base **[P][V]** [14:14](https://youtu.be/gVU5If1VsAM?t=854), [14:47](https://youtu.be/gVU5If1VsAM?t=887). Niente prove di flusso misurando le pareti con il calibro: misurano anche oscillazioni degli strati ed estrusione irregolare e risentono molto dell'errore del calibro **[P]** [13:32](https://youtu.be/gVU5If1VsAM?t=812) (come per il cubo, vedi [calibrazione](calibrazione.md)). Se il campione migliore è all'estremo della serie, sposta la base di 0,05 e ripeti **[P]** [15:01](https://youtu.be/gVU5If1VsAM?t=901).
5. **Retrazione.** Prova *Retraction test*: estrusore diretto con i valori predefiniti; Bowden fino a 6 mm con passo più largo **[P]** [15:25](https://youtu.be/gVU5If1VsAM?t=925), [15:30](https://youtu.be/gVU5If1VsAM?t=930). La retrazione cresce a ogni anello: scegli il primo anello buono e leggi la lunghezza nel G-code dell'anteprima a quell'altezza **[P][V]** [15:41](https://youtu.be/gVU5If1VsAM?t=941), [16:31](https://youtu.be/gVU5If1VsAM?t=991). Il valore va negli *override* del filamento **[P]** [16:42](https://youtu.be/gVU5If1VsAM?t=1002).
6. **Controllo.** Stampa lo stesso cubo con il profilo vecchio e quello nuovo, a pari profilo di stampa e con la parete esterna non rallentata **[P]** [16:53](https://youtu.be/gVU5If1VsAM?t=1013).

Prova della fonte (Factorian Designs, OrcaSlicer, stampante Bambu Lab, PLA bianco opaco e un TPU):
- PLA: flusso massimo passato da 12 (profilo generico) a 17 mm³/s, cioè ~40 % più veloce **[M]** [6:28](https://youtu.be/gVU5If1VsAM?t=388), [17:40](https://youtu.be/gVU5If1VsAM?t=1060); pareti e superficie superiore nettamente migliori, soprattutto per il flow ratio **[M][V]** [17:09](https://youtu.be/gVU5If1VsAM?t=1029). Il PA predefinito coincideva per caso con quello calibrato: raro **[P]** [17:09](https://youtu.be/gVU5If1VsAM?t=1029).
- TPU: da "quasi non stampabile" a ottimo: niente grumi (flusso massimo più basso), niente sottoestrusione sulla superficie superiore, spigoli netti (PA) **[M][V]** [17:43](https://youtu.be/gVU5If1VsAM?t=1063).
- Colori diversi dello stesso filamento danno quasi sempre valori simili, marche diverse sempre valori diversi **[P]** [18:42](https://youtu.be/gVU5If1VsAM?t=1122).

## Cosa si può fare già nel modello

- Il flusso massimo limita la velocità reale: a parità di flusso, linee più larghe o strati più alti vanno più piano **[D]**. Pezzi piccoli e sbalzi rallentano comunque, quindi le pareti a vista di pezzi piccoli escono con un K non calibrato **[P]** [10:52](https://youtu.be/gVU5If1VsAM?t=652).

## Esperienza

## Divergenze tra fonti


## Dubbi aperti

- Una sola fonte, legata a OrcaSlicer e a una stampante Bambu Lab; i nomi delle prove cambiano tra versioni di Orca.
- Il PA adattivo sulle Bambu Lab potrebbe funzionare con aggiornamenti successivi al video **[P]** [11:29](https://youtu.be/gVU5If1VsAM?t=689).
- La formula alternativa per la retrazione è solo a schermo: non riportata.
