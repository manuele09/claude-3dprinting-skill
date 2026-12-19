# Confronto text-to-cad vs SolidCraft (2026-12-19)

Stessa specifica ([SPECIFICA.md](SPECIFICA.md)), un agente per strumento, una sola prova (numeri indicativi).

| | text-to-cad 0.11.22 | SolidCraft 0.68.0 (CLI) |
|---|---|---|
| Requisiti fatti | 14/14 | 14/14 |
| Token dell'agente | ~85.000 | ~114.000 |
| Chiamate agli strumenti | 18 | 29 |
| Tempo | 4 min | 6 min |
| Errori dello strumento | 0 | 1 |
| Sorgente | Python, 202 righe | JSON, 871 righe |
| Modifica Pi 4 | codice aggiunto | 4 `--param`, sorgente intatto |
| DFM text-to-cad sul coperchio | 2 sbalzi sotto i denti, ~50 mm³ di supporto | 0 sbalzi, 0 supporto |
| Analisi di resistenza | sì (FEA) | no |
| GUI, assiemi con giunti | no | sì |

**Decisione:** resta text-to-cad, più economico e già integrato nella skill. SolidCraft è più completo ed è utile per ritocchi a mano o assiemi con parti mobili.
