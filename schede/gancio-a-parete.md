---
argomento: Gancio a parete robusto
sinonimi: [gancio, appendiabiti, wall hook, coat hook, supporto a sbalzo, mensola a sbalzo, cantilever]
fonti: [9-7Ky6kjXkk]
regole: [orientamento-e-carichi]
stato: provata-cad   # bozza | provata-cad | provata-stampa
---
# Gancio a parete robusto

- **Cosa risolve:** un gancio da avvitare al muro che regga carichi pesanti (cappotti, borse, catene) senza staccarsi tra gli strati né spaccarsi sulla vite.
- **Processo:** FDM, senza supporti.
- **Fonti:** [Slant 3D, "10x The Strength of Your 3D Prints"](../fonti/youtube/9-7Ky6kjXkk.md): versione finale da [7:19](https://youtu.be/9-7Ky6kjXkk?t=439) a [8:49](https://youtu.be/9-7Ky6kjXkk?t=529).
- **Regole richiamate:** [orientamento e carichi](../regole/orientamento-e-carichi.md).

Fonte di ogni affermazione: **[P]** detto, **[V]** visto, **[M]** misurato in una prova della fonte, **[D]** dedotto da Claude, **[C]** verificato da noi in CAD (DFM, FEA), **[E]** verificato da noi stampando. Accanto a [P], [V] e [M] c'è il minuto del video, cliccabile.

## Il pezzo finale

Un blocco compatto e pieno, che appoggia al muro con una faccia piana ed è fissato da **una sola vite** **[P][V]** [8:02](https://youtu.be/9-7Ky6kjXkk?t=482).
- Il braccio è un **cuneo pieno**: parte dal muro e sale in diagonale **[P][V]** [6:06](https://youtu.be/9-7Ky6kjXkk?t=366).
- La faccia superiore del cuneo è **smussata sui due lati fino a una cresta**, dove poggia il carico **[P][V]** [6:19](https://youtu.be/9-7Ky6kjXkk?t=379).
- Il foro della vite **attraversa il centro del corpo**, perpendicolare al muro **[P][V]** [7:40](https://youtu.be/9-7Ky6kjXkk?t=460).
- In alto, dove la piastra sporge oltre il cuneo, resta una **piccola aletta** **[P][V]** [7:56](https://youtu.be/9-7Ky6kjXkk?t=476).

Si stampa con **la faccia di appoggio al muro sul piatto** **[P]** [5:14](https://youtu.be/9-7Ky6kjXkk?t=314). Secondo il video cede prima la vite del gancio **[P]** [8:04](https://youtu.be/9-7Ky6kjXkk?t=484), e il pezzo usa meno materiale di un gancio a L tradizionale **[P]** [8:36](https://youtu.be/9-7Ky6kjXkk?t=516). Nessuna prova di carico è mostrata.

![Ricostruzione con text-to-cad](img/gancio-a-parete_iso.png)

## Le feature e il loro motivo

| Feature | Perché | Fonte |
|---|---|---|
| Faccia di appoggio al muro sul piatto | Il foro viene verticale in stampa e lo circondano perimetri circolari, che non si spaccano sotto la vite | [P] [5:14](https://youtu.be/9-7Ky6kjXkk?t=314), [7:18](https://youtu.be/9-7Ky6kjXkk?t=438) |
| Corpo pieno a cuneo tra muro e braccio | Con questo orientamento il braccio sporge attraverso gli strati: un braccio sottile si staccherebbe, una sezione larga e piena resiste | [P] [6:06](https://youtu.be/9-7Ky6kjXkk?t=366) |
| Sezione "grassa e tozza" | Come in una trave a I: i perimetri esterni fanno da ali, l'infill da anima. Più lontane dal centro sono le pareti, maggiore è il momento d'inerzia | [P] [6:39](https://youtu.be/9-7Ky6kjXkk?t=399), [6:50](https://youtu.be/9-7Ky6kjXkk?t=410) |
| Smussi laterali fino a una cresta | Il carico cade sempre nello stesso punto e attraversa tutto il corpo. Su uno spigolo farebbe torcere il pezzo, strappando gli strati | [P][V] [6:19](https://youtu.be/9-7Ky6kjXkk?t=379), [6:29](https://youtu.be/9-7Ky6kjXkk?t=389) |
| Una sola vite, al centro del corpo | Una seconda vite non servirebbe, perché il carico ne impegna comunque una sola. Al centro, le pareti del foro irrobustiscono il braccio | [P] [7:30](https://youtu.be/9-7Ky6kjXkk?t=450), [7:50](https://youtu.be/9-7Ky6kjXkk?t=470) |
| Piastra posteriore ridotta al minimo | Meno materiale e meno tempo di stampa, senza perdere resistenza | [P] [7:39](https://youtu.be/9-7Ky6kjXkk?t=459) |
| Aletta superiore | Estetica e materiale attorno alla zona superiore | [P] [7:56](https://youtu.be/9-7Ky6kjXkk?t=476) |
| Nessun supporto, nessun vuoto chiuso | I supporti non servono in produzione; vuoti e fessure possono causare deformazioni e difetti | [P] [4:36](https://youtu.be/9-7Ky6kjXkk?t=276), [4:44](https://youtu.be/9-7Ky6kjXkk?t=284) |

## Ricetta parametrica

La ricetta è una **ricostruzione [D]**: nel video la modellazione del pezzo finale non si vede (ultime schermate CAD a 6:48). Sono marcati solo i passi che hanno una fonte diversa.

**Parametri di input:**
- `d_gambo`, diametro del gambo della vite; `d_testa`, diametro della testa; tipo di testa (cilindrica o svasata);
- `L`, sporgenza del braccio; `α`, angolo tra braccio e muro; `B`, larghezza del gancio;
- materiale (vedi Varianti) e processo: `h`, `w`, `n`.

**Proporzioni indicative:**
- Nel video il pezzo è **compatto**: la piastra non è molto più alta del cuneo e la larghezza `B` è paragonabile alla sporgenza **[V]** [7:40](https://youtu.be/9-7Ky6kjXkk?t=460).
- Se il cuneo risulta alto e stretto come una pinna, le proporzioni sono sbagliate **[C]**.
- `α` circa 45–60°, stimato a occhio dalle immagini **[V]** [7:40](https://youtu.be/9-7Ky6kjXkk?t=460).

**Passi** (assi del modello: X = larghezza, Y = verticale sul muro, Z = distanza dal muro; il pezzo si modella già orientato per la stampa, con il muro su z = 0):

1. **Schizzo del profilo laterale nel piano YZ:** faccia di appoggio lungo z = 0; braccio inclinato di `α` fino alla punta; lato superiore del cuneo che torna verso il muro e forma la gola dove si appende il carico; un breve tratto per l'aletta.
2. **Base senza spigoli a lama [C]:** dove il braccio incontra il piatto con un angolo sotto i 45°, il bordo si assottiglia fino a zero. Interrompi il profilo con un breve tratto piatto, di almeno `2·w`, o smussa la base.
3. **Punta senza spigolo vivo [C]:** stesso problema alla punta del cuneo. Lascia un piatto o un raccordo di qualche `w`.
4. **Estrusione** della larghezza `B`.
5. **Smussi** sui due spigoli lunghi della faccia superiore del braccio, fino a formare la cresta. Lascia in cima un piccolo piatto: la cresta non deve tagliare.
6. **Foro passante** di diametro `d_gambo + gioco`, perpendicolare al muro, centrato nella larghezza, dentro la parte piena del cuneo **[P]** [7:40](https://youtu.be/9-7Ky6kjXkk?t=460). Il gioco dipende dalla stampante: in mancanza di una calibrazione usa 2–3 volte la tolleranza XY dichiarata.
7. **Sede per la testa della vite:** il foro esce sulla faccia inclinata, quindi serve una sede piana coassiale di diametro `d_testa + gioco` (conica se la testa è svasata). Lascia tra il fondo della sede e il muro almeno `2·d_gambo` di plastica piena.
8. **Smusso all'imbocco del foro sul piatto [C]:** circa `2·h`, compensa lo schiacciamento dei primi strati.

**Verifiche prima dell'STL:**
- `cad model dfm … --process printing --technology fdm`: zero sbalzi, nessuno spigolo a lama.
- Pareti attorno al foro di almeno `n·w` per lato.
- Se il carico è importante, verifica FEA con la faccia di appoggio bloccata e la forza sulla gola. È un confronto tra varianti, perché la FEA ignora la debolezza tra gli strati.

![Verifica FEA, 100 N sulla gola](img/gancio-a-parete_fea-100N.png)

## Varianti
- **Carichi leggeri:** il video parte da un gancio a L stampato sul fianco **[P]** [1:04](https://youtu.be/9-7Ky6kjXkk?t=64), che va bene per carichi leggeri. Ha però i fori con l'asse parallelo agli strati, che si spaccano **[P]** [1:21](https://youtu.be/9-7Ky6kjXkk?t=81). Preferisci comunque la versione finale.
- **Gancio più largo:** si può pensare a due cunei affiancati con un foro tra i due **[D]**. Da verificare.
- **Carico costante e pesante:** il PLA cede lentamente sotto un carico costante (creep), soprattutto se fa caldo. Per un carico permanente preferisci PETG o ASA, oppure sovradimensiona **[D]**. Il video non ne parla.

## Esperienza
- **2026-12-05 [C]:** ricostruzione con text-to-cad e CadQuery, con vite 4 mm, `L` = 45, `α` = 55°, `B` = 20, PLA 0.2/0.4 ([script](../prove/text-to-cad/gancio.py)).
  - Il controllo DFM segnala 2 spigoli a lama, alla punta e alla base: da qui i passi 2 e 3. Suggerisce anche lo smusso del passo 8.
  - Nessuno sbalzo e nessun supporto: l'orientamento della ricetta è il migliore tra quelli che il controllo classifica.
  - FEA a 100 N: picco di 4.3 MPa attorno alla sede della vite, contro 45 MPa di snervamento del PLA; spostamento 0.09 mm.
  - Il pezzo è venuto più alto e meno tozzo di quello del video. Da qui le proporzioni indicative.

## Divergenze tra fonti
- Nessuna: una sola fonte.

## Dubbi aperti
- Proporzioni esatte e angolo `α`: si leggono solo a occhio.
- Sede della testa della vite: nel video non si vede.
- Resistenza dichiarata nel titolo ("10x"): nessuna prova di carico mostrata. Da stampare e provare (stato `provata-stampa`).
