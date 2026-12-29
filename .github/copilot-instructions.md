# Istruzioni per il coding agent

Repo di ricerche per il gestionale del terzo settore. Lingua: italiano. Una ricerca per file in `ricerche/AAAA-MM-GG-argomento.md`.

## Quando una PR tocca `ricerche/`

1. Esegui `python3 scripts/readme_index.py --fix`, poi rileggi le righe aggiunte nel README.
2. Sistema a mano titolo e colonna **Stato**: riassumi in poche parole cosa resta da verificare (leggi le note "da verificare" della ricerca). Non lasciare "Da rivedere".
3. Esegui `python3 -m unittest discover -s tests` e `python3 scripts/readme_index.py --check`: devono passare.
4. Commit con Conventional Commits (es. `docs(readme): aggiorna indice ricerche`).
5. Se la PR è in bozza e la CI è verde, segnala come pronta per la revisione.

## Regole

- Non modificare il contenuto delle ricerche, salvo correzioni richieste in un commento.
- Non toccare `.github/workflows/` né `scripts/` senza richiesta esplicita.
- Non inventare fonti o dati.
- Il merge in `main` lo fa l'auto-merge quando la CI è verde: non fare merge manuali.
