---
argomento: Deformazione e warping
sinonimi: [warping, warp, deformazione, imbarcamento, angoli che si sollevano, corner lifting, distacco dal piano, bed adhesion, adesione al piano, ritiro, shrinkage, tensioni interne, ABS, ASA, PP, polipropilene, TPU, strato base, base layer, strato staccabile, peel-off layer, tear-off layer, interfaccia multimateriale, cambio filamento, filament change, M600, custom G-code, cut tool, brim, preriscaldamento, camera chiusa, enclosure]
fonti: [gbtlL8mTqJI, Fo42S22BTwg, 5aKl9MYshqY]
regole: [orientamento-e-carichi]
stato: bozza   # bozza | provata-cad | provata-stampa
---
# Deformazione e warping

- **Cosa risolve:** pezzi che si imbarcano o si staccano dal piano durante la stampa: per ritiro del materiale che si raffredda (warping) o perché il materiale non aderisce al piano (adesione); e, al contrario, materiali che aderiscono troppo e rovinano il piano.
- **Slicer:** tutti. Lo strato base di un altro materiale si imposta in PrusaSlicer con il cursore degli strati (*Change extruder* o *Add custom G-code*) o tagliando l'oggetto in Z (*Cut*, tasto C, *Cut into parts*) **[P]** [8:13](https://youtu.be/gbtlL8mTqJI?t=493), [8:31](https://youtu.be/gbtlL8mTqJI?t=511); secondo la fonte funziona allo stesso modo in OrcaSlicer e Bambu Studio **[P]** [9:28](https://youtu.be/gbtlL8mTqJI?t=568). Brim: *Brim type / width* (Orca/Bambu), *Brim* (PrusaSlicer) **[D]**.
- **Fonti:** [JanTec Engineering, "How to 3D Print Warp-Free on any Printer! Peel-off Layer Trick"](../fonti/youtube/gbtlL8mTqJI.md): strato base di PLA/PETG sotto ABS, ASA, TPU, PP 0:30–3:38 e 5:17–13:30, procedura 7:54–10:30 (PrusaSlicer, 2024).
  Tratti già individuati: [Maker's Muse, primo strato](../fonti/youtube/Fo42S22BTwg.md) 4:01–4:20 (brim); [Maker's Muse, velocità e costo](../fonti/youtube/5aKl9MYshqY.md) 12:33–12:55 (preriscaldamento per ABS).
- **Regole richiamate:** [orientamento e carichi](../regole/orientamento-e-carichi.md) O18 (stampare sul fianco favorisce il sollevamento delle estremità).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## In breve

1. **Prima capire quale dei due problemi è.** Warping: il materiale si ritira raffreddandosi, nascono tensioni interne e i bordi si staccano o il pezzo si piega, tanto più quanto il pezzo è grande (ABS si ritira di circa l'1%) **[P]** [6:13](https://youtu.be/gbtlL8mTqJI?t=373), [6:20](https://youtu.be/gbtlL8mTqJI?t=380). Adesione: il materiale non attacca al piano e già il primo strato si stacca (POM o PP su PEI) **[P]** [6:33](https://youtu.be/gbtlL8mTqJI?t=393).
2. **Più superficie di presa:** brim attaccato al pezzo, 4 giri o più: più adesione, meno warping, pezzi alti non si ribaltano **[P]** [4:01](https://youtu.be/Fo42S22BTwg?t=241). Dettagli in [calibrazione](calibrazione.md).
3. **Camera calda per ABS:** preriscaldare la stampante mentre si prepara lo slicing, così la camera è già calda quando parte la stampa; se parte a freddo la camera può non scaldarsi abbastanza e il pezzo si imbarca **[P]** [12:17](https://youtu.be/5aKl9MYshqY?t=737), [12:33](https://youtu.be/5aKl9MYshqY?t=753).
4. **Strato base di un altro materiale** (PLA o PETG) che aderisce bene sia al piano sia al materiale del pezzo: su piani standard e con meno energia **[P]** [1:15](https://youtu.be/gbtlL8mTqJI?t=75), [0:44](https://youtu.be/gbtlL8mTqJI?t=44), [0:17](https://youtu.be/gbtlL8mTqJI?t=17), anche con stampante aperta e piano a 60 °C **[P]** [11:59](https://youtu.be/gbtlL8mTqJI?t=719). Basta un cambio filamento manuale, non serve una stampante multimateriale **[P]** [0:17](https://youtu.be/gbtlL8mTqJI?t=17). Vedi sotto le coppie che funzionano.
5. **Pezzi grandi e larghi in ABS/ASA:** lo strato base non basta, servono piano riscaldato a temperatura piena e camera chiusa, perché le forze di warping sono troppo forti **[P]** [6:52](https://youtu.be/gbtlL8mTqJI?t=412), [7:30](https://youtu.be/gbtlL8mTqJI?t=450).

## Strato base di un altro materiale

L'idea: due materiali **compatibili** (aderiscono bene tra loro), di cui uno aderisce meglio dell'altro ai piani comuni; il primo fa da base **[P]** [1:15](https://youtu.be/gbtlL8mTqJI?t=75). Serve in due casi: materiali che non attaccano al piano o si imbarcano, e materiali che attaccano troppo e possono rompere il piano (TPU su PEI liscio), dove la base rende facile staccare il pezzo **[P]** [1:30](https://youtu.be/gbtlL8mTqJI?t=90), [2:09](https://youtu.be/gbtlL8mTqJI?t=129).

| Pezzo su base | Esito | Base staccabile? | Fonte |
|---|---|---|---|
| ABS su PLA | Warping molto ridotto e affidabile su pezzi piccoli (anche con filamenti di marche diverse); su pezzi grandi e larghi resta warping, stampe interrotte | No: PLA e ABS si legano troppo | [P] [5:38](https://youtu.be/gbtlL8mTqJI?t=338), [6:52](https://youtu.be/gbtlL8mTqJI?t=412), [7:04](https://youtu.be/gbtlL8mTqJI?t=424), [7:13](https://youtu.be/gbtlL8mTqJI?t=433) |
| ASA su PLA | Nessun warping visibile, buona adesione tra gli strati dell'ASA; si comporta come ABS su PLA | **Sì**: il PLA si stacca dall'ASA, che resta un pezzo di solo ASA | [P] [10:50](https://youtu.be/gbtlL8mTqJI?t=650), [11:02](https://youtu.be/gbtlL8mTqJI?t=662), [7:20](https://youtu.be/gbtlL8mTqJI?t=440), [12:05](https://youtu.be/gbtlL8mTqJI?t=725) |
| TPU su PLA o PETG | Ottima adesione al piano, il pezzo si stacca facilmente a piano freddo | No: la base resta attaccata al TPU (forse con carta abrasiva o calore). Va bene se il lato inferiore non deve essere elastico (piedini) | [P] [2:31](https://youtu.be/gbtlL8mTqJI?t=151), [3:08](https://youtu.be/gbtlL8mTqJI?t=188), [3:23](https://youtu.be/gbtlL8mTqJI?t=203) |
| PP su PLA | Non funziona: il PP non attacca al PLA | — | [P] [12:40](https://youtu.be/gbtlL8mTqJI?t=760) |
| PP su PETG | Aderiscono abbastanza; gli angoli si staccano un po' col tempo ma la stampa riesce. Da provare solo su pezzi piccoli | non detto | [P] [12:51](https://youtu.be/gbtlL8mTqJI?t=771), [13:05](https://youtu.be/gbtlL8mTqJI?t=785) |

Condizioni delle prove: Prusa MK3S (pezzi grandi in ABS) e Prusa XL (ASA), PrusaSlicer **[P]** [5:17](https://youtu.be/gbtlL8mTqJI?t=317), [10:43](https://youtu.be/gbtlL8mTqJI?t=643); piano a 60 °C per tutta la stampa, stampante aperta in un'officina fredda per l'ASA **[P]** [10:55](https://youtu.be/gbtlL8mTqJI?t=655), [11:59](https://youtu.be/gbtlL8mTqJI?t=719). Base di 2 strati a 0,2 mm per ABS e TPU/PETG, 3 strati per l'ASA **[P]** [8:39](https://youtu.be/gbtlL8mTqJI?t=519), [2:51](https://youtu.be/gbtlL8mTqJI?t=171), [10:50](https://youtu.be/gbtlL8mTqJI?t=650). Prove qualitative, senza misure del warping **[D]**.

### Base staccabile con linguetta (ASA su PLA)

- La base di PLA è sagomata come l'impronta del pezzo, con una **linguetta che sporge** oltre il bordo da afferrare per tirare: la fonte la disegna come oggetto separato da unire a qualunque modello nello slicer **[P]** [11:21](https://youtu.be/gbtlL8mTqJI?t=681); linguetta con la scritta "PULL" **[V]** [11:57](https://youtu.be/gbtlL8mTqJI?t=717).
- L'idea viene dal fatto che, sulla torre di spurgo, le linee di ASA attaccavano poco al PLA **[P]** [11:13](https://youtu.be/gbtlL8mTqJI?t=673): la base tiene durante la stampa ma si stacca a mano dopo **[P]** [11:21](https://youtu.be/gbtlL8mTqJI?t=681).
- **Strati pieni del fondo del pezzo:** con 3 strati pieni di fondo, dopo aver tolto la base il fondo mostrava il riempimento; con 5 il fondo è pulito **[P]** [11:38](https://youtu.be/gbtlL8mTqJI?t=698). Motivo **[D]**: gli strati sopra la base vanno contati come fondo del pezzo finale, quindi servono abbastanza strati pieni oltre a quelli della base.

## Procedura nello slicer

1. **Stampante multimateriale** (toolchanger, MMU, AMS): affettare, portare il cursore degli strati al punto del cambio, clic destro sul "+" → *Change extruder* **[P]** [7:54](https://youtu.be/gbtlL8mTqJI?t=474), [8:13](https://youtu.be/gbtlL8mTqJI?t=493).
2. **Per più libertà** (impostazioni diverse per base e pezzo): tagliare l'oggetto in Z con *Cut* (tasto C) a quota = numero di strati della base × altezza strato, *Cut into parts*; poi assegnare materiale e impostazioni a ciascuna parte **[P]** [8:26](https://youtu.be/gbtlL8mTqJI?t=506), [8:39](https://youtu.be/gbtlL8mTqJI?t=519).
3. **Temperatura del piano:** se i due materiali hanno temperature di piano diverse, mettere lo stesso valore in entrambi i profili filamento (ABS su PLA: 60 °C) **[P]** [9:08](https://youtu.be/gbtlL8mTqJI?t=548).
4. **Stampante a un ugello senza sistema multimateriale:** affettare con il profilo del materiale della base, portare il cursore al primo strato del pezzo, clic destro sul "+" → *Add custom G-code* **[P]** [9:28](https://youtu.be/gbtlL8mTqJI?t=568), e scrivere **[V]** [10:08](https://youtu.be/gbtlL8mTqJI?t=608):
   ```
   M104 S{T}
   M600
   M109 S{T}
   ```
   con `{T}` = temperatura dell'ugello per il materiale del pezzo. `M600` è il cambio filamento, `M109` porta l'ugello in temperatura e aspetta **[P]** [9:43](https://youtu.be/gbtlL8mTqJI?t=583). `M104` prima del cambio alza la temperatura senza aspettare: il processo è più rapido e l'ugello è abbastanza caldo da spurgare il nuovo materiale **[P]** [10:07](https://youtu.be/gbtlL8mTqJI?t=607). Funziona sulle stampanti Marlin; con Klipper serve una macro per `M600` **[P]** [10:22](https://youtu.be/gbtlL8mTqJI?t=622).

## Cosa si può fare già nel modello

- **Base staccabile come parte del modello:** uno strato sottile (pochi strati) sotto tutta l'impronta, con una linguetta che sporge dal bordo, da stampare nel materiale della base **[P]** [2:51](https://youtu.be/gbtlL8mTqJI?t=171), [11:21](https://youtu.be/gbtlL8mTqJI?t=681). Esportarla come corpo separato evita il taglio nello slicer **[D]**.
- **Idee non ancora provate dalla fonte:** riempimento in parte di PLA per scaricare le tensioni del pezzo **[P]** [7:44](https://youtu.be/gbtlL8mTqJI?t=464); PETG come supporto per PP, che attacca abbastanza da reggere gli sbalzi e si stacca facilmente **[P]** [13:17](https://youtu.be/gbtlL8mTqJI?t=797).
- Stampare sul fianco per avere gli strati lungo il carico favorisce il sollevamento delle estremità con i materiali che si imbarcano: [regola O18](../regole/orientamento-e-carichi.md).

## Esperienza

## Divergenze tra fonti

## Dubbi aperti

- Quanto lo strato base riduca il warping non è misurato: le prove sono qualitative e su pochi pezzi **[D]**.
- Resistenza dell'interfaccia ABS-PLA e PP-PETG nel pezzo finito: la fonte annuncia prove di trazione in un video futuro **[P]** [13:17](https://youtu.be/gbtlL8mTqJI?t=797).
- Il trucco della temperatura del piano uguale vale anche con camera chiusa o piano più caldo per l'ABS? Non provato **[D]**.
