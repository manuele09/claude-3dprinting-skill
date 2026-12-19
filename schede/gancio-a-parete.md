# Gancio a parete robusto

- **Cosa risolve:** un gancio da avvitare al muro che regga carichi pesanti (cappotti, borse, catene) senza staccarsi tra gli strati né spaccarsi sulla vite.
- **Sinonimi:** gancio, appendiabiti, wall hook, coat hook, supporto a sbalzo, mensola a sbalzo, cantilever.
- **Processo:** FDM, senza supporti.
- **Fonti:** [Slant 3D, "10x The Strength of Your 3D Prints"](../fonti/youtube/9-7Ky6kjXkk.md): versione finale da [7:19](https://youtu.be/9-7Ky6kjXkk?t=439) a [8:49](https://youtu.be/9-7Ky6kjXkk?t=529).
- **Regole richiamate:** [orientamento e carichi](../regole/orientamento-e-carichi.md).

Fonte di ogni affermazione: **[P]** parlato, **[V]** visto, **[D]** dedotto, **[E]** esperienza nostra. Accanto a [P] e [V] c'è il minuto del video, cliccabile.

## Il pezzo finale

Un blocco compatto e pieno, che appoggia al muro con una faccia piana ed è fissato da **una sola vite** **[P][V]**.
- Il braccio è un **cuneo pieno**: parte dal muro e sale in diagonale.
- La faccia superiore del cuneo è **smussata sui due lati fino a una cresta**, dove poggia il carico **[P][V]**.
- Il foro della vite **attraversa il centro del corpo**, perpendicolare al muro **[P][V]**.
- In alto, dove la piastra sporge oltre il cuneo, resta una **piccola aletta** **[P][V]**.

Si stampa con **la faccia di appoggio al muro sul piatto** **[P]**. Secondo il video, cede prima la vite del gancio, e il pezzo usa meno materiale di un gancio a L tradizionale **[P]**.

![Ricostruzione con text-to-cad](img/gancio-a-parete_iso.png)

## Le feature e il loro motivo

| Feature | Perché | Fonte |
|---|---|---|
| Faccia di appoggio al muro sul piatto | Il foro viene verticale in stampa e lo circondano perimetri circolari, che non si spaccano sotto la vite | [P] [5:08](https://youtu.be/9-7Ky6kjXkk?t=308), [7:19](https://youtu.be/9-7Ky6kjXkk?t=439) |
| Corpo pieno a cuneo tra muro e braccio | Con questo orientamento il braccio sporge attraverso gli strati: un braccio sottile si staccherebbe, una sezione larga e piena resiste | [P] [6:10](https://youtu.be/9-7Ky6kjXkk?t=370) |
| Sezione "grassa e tozza" | Come in una trave a I: i perimetri esterni fanno da ali, l'infill da anima. Più lontane dal centro sono le pareti, maggiore è il momento d'inerzia | [P] [6:43](https://youtu.be/9-7Ky6kjXkk?t=403) |
| Smussi laterali fino a una cresta | Il carico cade sempre nello stesso punto e attraversa tutto il corpo. Su uno spigolo farebbe torcere il pezzo, strappando gli strati | [P][V] [6:10](https://youtu.be/9-7Ky6kjXkk?t=370) |
| Una sola vite, al centro del corpo | Una seconda vite non servirebbe, perché il carico ne impegna comunque una sola. Al centro, le pareti del foro irrobustiscono il braccio | [P] [7:19](https://youtu.be/9-7Ky6kjXkk?t=439) |
| Piastra posteriore ridotta al minimo | Meno materiale e meno tempo di stampa, senza perdere resistenza | [P] [7:19](https://youtu.be/9-7Ky6kjXkk?t=439), [8:20](https://youtu.be/9-7Ky6kjXkk?t=500) |
| Aletta superiore | Estetica e materiale attorno alla zona superiore | [P] [7:19](https://youtu.be/9-7Ky6kjXkk?t=439) |
| Nessun supporto, nessun vuoto chiuso | Vincolo di produzione; i vuoti possono causare deformazioni e difetti. Non è detto in questo video: è un principio generale di Slant 3D | [D] |

## Ricetta parametrica

**Parametri di input:**
- `d_vite`, diametro della testa della vite;
- `L`, sporgenza del braccio;
- `α`, angolo tra braccio e muro;
- `B`, larghezza del gancio;
- processo: `h`, `w`, `n`.

**Proporzioni indicative [V][D]:**
- Nel video il pezzo è **compatto**: la piastra non è molto più alta del cuneo e la larghezza `B` è paragonabile alla sporgenza.
- Se il cuneo risulta alto e stretto come una pinna, le proporzioni sono sbagliate **[E]**.
- `α` circa 45–60° a occhio **[V]**.

**Passi** (assi del modello: X = larghezza, Y = verticale sul muro, Z = distanza dal muro; il pezzo si modella già orientato per la stampa, con il muro su z = 0):

1. **Schizzo del profilo laterale nel piano YZ:**
   - faccia di appoggio lungo z = 0;
   - braccio inclinato di `α` fino alla punta;
   - lato superiore del cuneo che torna verso il muro e forma la gola dove si appende il carico;
   - un breve tratto per l'aletta.
2. **Base senza spigoli a lama [E]:** dove il braccio incontra il piatto con un angolo sotto i 45°, il bordo si assottiglia fino a zero. Interrompi il profilo con un breve tratto piatto, di almeno `2·w`, o smussa la base.
3. **Punta senza spigolo vivo [E]:** stesso problema alla punta del cuneo. Lascia un piatto o un raccordo di qualche `w`.
4. **Estrusione** della larghezza `B`.
5. **Smussi** sui due spigoli lunghi della faccia superiore del braccio, fino a formare la cresta. Lascia in cima un piccolo piatto: la cresta non deve tagliare.
6. **Foro passante** `d_vite + gioco` (circa 0.3–0.5 mm), perpendicolare al muro, centrato nella larghezza, dentro la parte piena del cuneo **[P][V]**.
7. **Sede per la testa della vite [D]:** il foro esce sulla faccia inclinata, quindi serve una sede piana coassiale. Lascia `seat ≥ 5–6 mm` di plastica tra testa e muro.
8. **Smusso di circa 0.3–0.5 mm all'imbocco del foro sul piatto [E]:** compensa lo schiacciamento dei primi strati.

**Verifiche prima dell'STL:**
- `cad model dfm … --process printing --technology fdm`: zero sbalzi, nessuno spigolo a lama.
- Pareti attorno al foro di almeno `n·w` per lato.
- Se il carico è importante, verifica FEA con la faccia di appoggio bloccata e la forza sulla gola. È un confronto tra varianti, perché la FEA ignora la debolezza tra gli strati.

![Verifica FEA, 100 N sulla gola](img/gancio-a-parete_fea-100N.png)

## Varianti
- **Carichi leggeri:** il video parte da un gancio a L stampato sul fianco, che va bene per carichi leggeri. Ha però il foro con l'asse parallelo agli strati, che si spacca **[P]**. Preferisci comunque la versione finale.
- **Gancio più largo:** si può pensare a due cunei affiancati con un foro tra i due **[D]**. Da verificare.

## Esperienza
- **2026-12-05 [E]:** ricostruzione con text-to-cad e flowful (CadQuery), con vite 4 mm, `L` = 45, `α` = 55°, `B` = 20, PLA 0.2/0.4 ([script](../prove/text-to-cad/gancio.py)).
  - Il controllo DFM segnala 2 spigoli a lama, alla punta e alla base: da qui i passi 2 e 3. Suggerisce anche lo smusso del passo 8.
  - Nessuno sbalzo e nessun supporto: l'orientamento della ricetta è il migliore tra quelli che il controllo classifica.
  - FEA a 100 N: picco di 4.3 MPa attorno alla sede della vite, contro 45 MPa di snervamento del PLA; spostamento 0.09 mm.
  - Il pezzo è venuto più alto e meno tozzo di quello del video. Da qui le proporzioni indicative.

## Dubbi aperti
- Proporzioni esatte e angolo `α`: si leggono solo a occhio.
- Sede della testa della vite: nel video non si vede.
- Resistenza dichiarata nel titolo ("10x"): nessuna prova di carico mostrata.
- Da stampare e provare.
