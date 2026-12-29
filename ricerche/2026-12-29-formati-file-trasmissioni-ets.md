# Formati dei file di trasmissione per ODV, APS ed ETS

Data: 2026-12-29. Domanda di Luca: quali formati servono per le trasmissioni di ODV/APS/ETS verso Agenzia delle Entrate e Ministero? È davvero il PDF/A? Che formato hanno i file scaricabili da RUNTS e dal cassetto fiscale per il 5 per mille?

## Risposta breve

- **RUNTS (Ministero del Lavoro):** sì, PDF/A. Gli atti e i documenti allegati alle istanze vanno in PDF/A. Per il deposito del bilancio la Regione Piemonte (che gestisce l'ufficio RUNTS regionale) precisa: PDF/A, **non firmati digitalmente**, max 8 MB per documento, bilancio per competenza in un unico file classificato "BILANCIO D'ESERCIZIO".
- **XBRL:** per il bilancio ETS **non ho trovato** nessuna fonte ufficiale che lo imponga al RUNTS. XBRL Italia ha solo proposto una tassonomia ETS (bozza 2022), lasciando la decisione al Ministero. L'XBRL obbligatorio vale per il Registro Imprese, non per il RUNTS.
- **Agenzia delle Entrate:** il PDF/A **non** è il formato delle trasmissioni fiscali. Sono file telematici in tracciato di testo a record fissi (es. comunicazione erogazioni liberali agli ETS: ASCII, righe a posizione fissa fino a 1800 caratteri, fine riga CR+LF), inviati con Entratel/Fisconline.
- **5 per mille:** gli elenchi pubblicati dal Ministero del Lavoro sono **PDF e CSV (spesso in .zip)**. Quelli dell'Agenzia delle Entrate sono **PDF**. Per il cassetto fiscale non ho trovato fonti pubbliche: serve l'accesso reale.

## Dettaglio per fonte

### Ministero del Lavoro, RUNTS
- Allegato tecnico al decreto direttoriale n. 249 (sezioni 4.1 d e 5.1): "l'allegazione dei documenti (ove previsto firmati digitalmente) in formato PDF/A"; i documenti dell'istanza protocollata devono essere in PDF/A. Firma CAdES solo per la distinta presentata dal notaio o quando la delega lo prevede. Il documento non indica XBRL né un formato dati strutturato per il bilancio. Rimanda all'Allegato B (non letto).
  - https://www.lavoro.gov.it/documenti/allegato-tecnico-dd-249-del-08102026
- Regione Piemonte, deposito bilanci: PDF/A non firmato, 8 MB per documento, file unico per il bilancio per competenza. Fonte regionale, non ministeriale.
  - https://www.regione.piemonte.it/web/temi/diritti-politiche-sociali/politiche-sociali/terzo-settore/deposito-bilanci
- DM 2/2026 (modifica art. 20 c. 5 DM 106/2020): termine di deposito a 180 giorni dalla chiusura dell'esercizio, nuove relazioni da allegare (organo di controllo, revisore; per le fondazioni la delibera). Nessuna indicazione di formato nella pagina letta. Operativo dal 9 aprile 2026.
  - https://lavoro.gov.it/notizie/pagine/runts-pubblicato-gazzetta-ufficiale-il-dm-22026-recante-modifiche-al-dm-1062020
- XBRL Italia, documento sulla bozza di tassonomia ETS (2022): auspica il deposito in XBRL, decisione al Ministero. Solo proposta.
  - https://www.xbrl.org/wp-content/uploads/sites/5/2022/07/documento-di-accompagnamento-alla-bozza-della-tassonomia-ETS_2022-05-31.pdf

### Ministero del Lavoro, 5 per mille
Pagine "Anno 2025" e "Anno 2025 elenco dei pagamenti effettuati":
- elenco enti accreditati: PDF e CSV (versioni v2, v3);
- elenchi dei pagamenti: PDF e CSV compresso in .zip (beneficiari sopra e sotto 500mila euro); il secondo elenco sotto 500mila è solo CSV in .zip.
  - https://lavoro.gov.it/temi-e-priorita/terzo-settore-e-responsabilita-sociale-delle-imprese/focus/cinque-mille/pagine/anno-2025
  - https://lavoro.gov.it/temi-e-priorita/terzo-settore-e-responsabilita-sociale-delle-imprese/focus/cinque-mille/pagine/anno-2025-elenco-dei-pagamenti-effettuati

### Agenzia delle Entrate
- Comunicazione erogazioni liberali agli ETS, specifiche tecniche (25/10/2023): tracciato a record fissi, tipi record 0 (testa), 1 (erogazioni), 2 (rimborsi), 9 (coda); ASCII, CR+LF. Nome file, compressione, firma e canale non risultano dal testo letto.
  - https://www.agenziaentrate.gov.it/portale/documents/20143/5963244/Erogazioni_Enti_Terzo_Settore-SpecificheTecniche_20231025.pdf/7245128b-b998-b0e1-e102-b437cb083bbc
- Elenchi 5 per mille (ammessi al contributo): pubblicati come PDF nell'area tematica 5x1000. Il comunicato stampa 2024 non cita né formato né cassetto fiscale.
  - https://www.agenziaentrate.gov.it/portale/area-tematica-5x1000

## Da verificare
1. Allegato B al DD 249 e Manuale utente RUNTS: confermare se per i bilanci è richiesto solo PDF/A o anche un file strutturato (XBRL).
2. Cassetto fiscale: formato dei file sul 5 per mille richiede accesso autenticato (non verificabile da qui).
3. Specifiche tecniche EAS e Redditi ENC: i PDF delle specifiche non sono stati letti per intero (nome file, compressione, firma).
4. Date dei documenti sul sito del Ministero (2026) lette come pubblicate: da ricontrollare sulla fonte.
