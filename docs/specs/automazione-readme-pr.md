# Specifica: automazione README e PR per le ricerche

- Stato: bozza
- Data: 2026-12-29

## Obiettivo

Quando una PR aggiunge o modifica file in `ricerche/`, il README (indice) deve restare allineato e la PR deve arrivare in `main` senza passaggi manuali, tranne l'approvazione umana dove richiesta.

## Requisiti

- R1. Ogni file `ricerche/AAAA-MM-GG-*.md` deve comparire nell'indice del README con un link. Un file mancante fa fallire il controllo.
- R2. Un link nell'indice che punta a un file inesistente fa fallire il controllo.
- R3. Lo script `scripts/readme_index.py --fix` aggiunge le righe mancanti (data dal nome file, titolo dal primo `# ` o dal campo `title:` del front matter, stato "Da rivedere"), senza toccare le righe esistenti, in ordine di data e poi di nome file.
- R4. `--fix` è idempotente: una seconda esecuzione non cambia nulla.
- R5. La CI esegue test dello script e `--check` su ogni PR verso `main`.
- R6. Il coding agent di Copilot lavora secondo `.github/copilot-instructions.md`: aggiorna il README (e la colonna Stato con giudizio), rende la PR pronta (non bozza) e corregge la CI se fallisce.
- R7. Una PR pronta, con CI verde, che tocca solo `ricerche/`, `README.md` e `docs/` viene messa in auto-merge (squash) verso `main`.

## Fuori ambito

- Verifica dei contenuti delle ricerche.
- Merge di PR che toccano codice o workflow: restano manuali.

## Limiti noti di GitHub

- Un commento `@copilot` o l'assegnazione a Copilot fatti con `GITHUB_TOKEN` non avviano l'agente: serve un token personale (secret `COPILOT_PAT`).
- Le PR create da Copilot aspettano l'approvazione manuale dei workflow, salvo disattivare l'opzione nelle impostazioni Actions.
- L'auto-merge richiede l'impostazione "Allow auto-merge" e una regola su `main` con check obbligatorio, altrimenti non attende la CI.
