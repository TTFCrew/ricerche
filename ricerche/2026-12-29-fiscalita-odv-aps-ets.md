# Fiscalità di ODV, APS ed ETS

- Data ricerca: 2026-12-29
- Origine: documento "Fiscalità di ODV, APS ed ETS" (https://claude.ai/artifact/PcUpgB3xrM7FEwdMho5LRY)
- Stato: **parte dei dati non verificata** (IRAP, imposte indirette, 5 per mille). Far rivedere a un commercialista del terzo settore prima di implementare.

## Sintesi

Dal 1° gennaio 2026 ODV e APS hanno un regime forfettario dedicato (art. 86 CTS, soglia 85.000 €), mentre gli altri ETS non commerciali usano l'art. 80 con coefficienti a scaglioni. ODV e APS sono sottotipi di ETS: la differenza fiscale sta nel regime forfettario e nel coefficiente, 1% per le ODV e 3% per le APS.

| Aspetto | ODV | APS | ETS generico (non commerciale) |
|---|---|---|---|
| Base normativa | artt. 79, 84, 86 CTS | artt. 79, 85, 86 CTS | artt. 79, 80 CTS |
| Forfettario | Sì, art. 86, ricavi commerciali ≤ 85.000 € | Sì, art. 86, ricavi commerciali ≤ 85.000 € | Opzione art. 80, triennale |
| Coefficiente di redditività | 1% | 3% | Servizi 7% / 10% / 17%; altre attività 5% / 7% / 14% (soglie 130.000 e 300.000 €) |
| IVA sulle operazioni attive | Disapplicata nel forfettario | Disapplicata nel forfettario | Regime ordinario o forfettario IVA art. 80 |
| Detrazione IVA sugli acquisti | Non ammessa nel forfettario | Non ammessa nel forfettario | Secondo il regime scelto |
| Detrazione erogazioni dei donatori | 35% fino a 30.000 € | 30% fino a 30.000 € | 30% fino a 30.000 € |
| Legge 398/1991 | Non più applicabile | Non più applicabile | Non più applicabile |

Le cifre su IRAP, imposte indirette e 5 per mille **non sono state verificate** su fonti aperte.

## Quadro generale

L'ETS è la categoria generale del D.Lgs. 117/2017 (CTS); ODV e APS ne sono due tipologie, e le norme fiscali valgono per chi è iscritto al RUNTS, condizione necessaria e sufficiente secondo Namirial. Le norme fiscali del CTS sono operative dal 1° gennaio 2026, dopo il via libera UE.

- Le attività di interesse generale sono non commerciali se i ricavi non superano i costi di oltre il 6%, per non più di tre periodi d'imposta consecutivi (art. 79, c. 2-bis).
- Gli artt. 84 e 85 regolano le attività verso i soci di ODV e APS, con regole più permissive del TUIR.
- L'anagrafe ONLUS è cancellata dal 1° gennaio 2026: le ex ONLUS dovevano iscriversi al RUNTS entro il 31 marzo 2026, altrimenti perdono le agevolazioni.
- Gli aiuti sono soggetti a de minimis (UE 1407/2013) e SIEG (UE 360/2012), con tetti triennali di 300.000 o 500.000 € (art. 88).

## Imposte dirette (IRES, IRAP)

Nel forfettario art. 86 il reddito commerciale di ODV e APS si ottiene applicando 1% (ODV) o 3% (APS) ai ricavi commerciali; per l'ETS generico l'art. 80 usa coefficienti a scaglioni.

- **Soglia ODV/APS:** ricavi commerciali fino a 85.000 € (prima 130.000 € con la L. 398/91). Le entrate non commerciali non contano per la soglia. Nel primo anno e per gli enti nuovi basta prevedere di restare sotto, proporzionando ai giorni di attività.
- **Soglia ETS generico:** nessun tetto, coefficienti 7%, 10%, 17% per i servizi e 5%, 7%, 14% per le altre attività, su ricavi fino a 130.000 €, fino a 300.000 € e oltre. All'imponibile si sommano plusvalenze, dividendi e proventi immobiliari. L'opzione dura tre anni ed esclude dagli ISA.
- **Adempimenti ODV/APS forfettari:** niente contabilità generale né ritenute alla fonte; restano conservazione dei documenti e dichiarazione dei redditi.
- **IRAP (da verificare):** l'art. 86 la include nel forfettario secondo Camera e Namirial; aliquota e deduzioni regionali non sono verificate e vanno controllate prima di implementarle.

## IVA e imposte indirette

Nel forfettario art. 86 ODV e APS non applicano l'IVA sulle vendite e non la detraggono sugli acquisti, senza dichiarazione annuale né LIPE.

- Le fatture riportano il codice natura N2.2 (circolare AdE 1/E del 2026, come riferisce la fonte).
- Dal 2026 non esiste più l'IVA al 50% dell'opzione L. 398/91.
- Gli enti in art. 86 sono esclusi dallo split payment; vi rientrano le ODV/APS sopra 85.000 € di ricavi commerciali e gli enti associativi diversi da ODV/APS.
- Il comma 3 dell'art. 19-bis2 (rettifica generalizzata della detrazione al cambio di regime) è abrogato dal D.Lgs. 186/2025; restano le rettifiche analitiche.
- La riforma IVA degli enti associativi (art. 5 DL 146/2021) è rinviata al 1° gennaio 2036 dal D.Lgs. 186/2025.
- **Imposte indirette (da verificare):** registro, ipotecarie e catastali, successioni, bollo non verificate. Il CTS prevede agevolazioni agli artt. 82 e seguenti, da leggere prima di modellarle.

## Erogazioni liberali e 5 per mille

Chi dona a un ETS detrae il 30% dell'importo, il 35% se il beneficiario è una ODV, fino a 30.000 € l'anno; in alternativa deduce fino al 10% del reddito complessivo, e per enti e società è l'unica strada. La detrazione richiede pagamento tracciabile.

**5 per mille (da verificare):** non verificato su fonti aperte. Serve la fonte ufficiale (Agenzia delle Entrate, elenchi annuali) prima di progettare la gestione.

## Implicazioni per il gestionale

Il regime fiscale è un dato dell'ente, perché cambiano soglie, coefficienti e adempimenti.

- Campi per tipo (ODV, APS, altro ETS), iscrizione RUNTS e regime scelto (art. 86, art. 80 opzionale, ordinario).
- Contatore dei ricavi commerciali separato dalle entrate non commerciali, con allarme sull'85.000 € (ODV/APS).
- Controllo del margine del 6% per le attività di interesse generale, su tre esercizi consecutivi.
- Fatture con N2.2 nel forfettario art. 86 e gestione dello split payment nei casi fuori regime.
- Ricevute per erogazioni liberali con pagamento tracciabile e aliquota di detrazione per tipo di ente (35% ODV).
- Monitoraggio de minimis e SIEG per i contributi.

## Fonti

- Namirial: <https://focus.namirial.com/it/enti-terzo-settore-riforma-fiscale-2026/>
- TeamSystem, regime forfettario ETS: <https://www.teamsystem.com/magazine/terzo-settore/regime-forfettario-ets/>
- Informazione Fiscale: <https://www.informazionefiscale.it/regime-forfettario-associazioni-aps-odv-limiti-fiscali>
- Camera, regime fiscale ETS: <https://temi.camera.it/leg19/post/il-regime-fiscale-degli-enti-del-terzo-settore.html>
- Fisco e Tasse: <https://www.fiscoetasse.com/approfondimenti/17235-ets-il-nuovo-regime-forfettario-e-le-novita-fiscali-dal-2026.html>
- TeamSystem, riforma IVA: <https://www.teamsystem.com/magazine/terzo-settore/riforma-iva-terzo-settore-proroga/>
- TeamSystem, donazioni: <https://www.teamsystem.com/magazine/terzo-settore/donazioni-ets-vantaggi-fiscali/>
