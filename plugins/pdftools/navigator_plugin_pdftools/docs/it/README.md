# Strumenti PDF

Gli strumenti PDF lavorano sui file PDF selezionati nel pannello: quelli marcati, o quello sotto il cursore. Si trovano
in `Utilità > Plugin > Strumenti PDF`; *Ruota pagine* ed *Estrai pagine* sono anche nel menu del tasto destro di un PDF
(sotto *Plugin*).

Ogni nuovo file va accanto all'originale, nella stessa directory, e un file esistente non viene mai sovrascritto: un
nome già occupato riceve un numero, come in `merged (2).pdf`. L'unica eccezione è *Ruota pagine* con
*Sostituisci l'originale*. Un file viene scritto per intero o per niente, e un'operazione lunga mostra il suo
avanzamento e può essere interrotta.

## Unisci

`Unisci...` mette le pagine dei PDF selezionati (due o più) una dopo l'altra in un nuovo file. Il riquadro li elenca
nell'ordine in cui seguiranno le loro pagine: spostarne uno con *Su* e *Giù*, e dare un nome al nuovo file
(`merged.pdf` all'inizio).

## Dividi in pagine

Ogni pagina di ciascun PDF selezionato diventa un file a sé: `report.pdf` dà `report-001.pdf`, `report-002.pdf` e così
via.

## Estrai pagine

Chiede quali pagine, poi le scrive, nell'ordine indicato, in un nuovo file che prende il nome da esse:
`report-p1-3,5.pdf`. Le pagine si indicano come in una finestra di stampa: `1-3, 5, 8-` sono le pagine da 1 a 3, la
pagina 5 e dalla pagina 8 alla fine; `3,1` mette la pagina 3 prima della pagina 1.

## Ruota pagine

Chiede quali pagine (tutte all'inizio) e in che verso: 90 gradi in senso orario, 180 gradi o 90 gradi in senso
antiorario. Il risultato va in `report-rotated.pdf` o, con *Sostituisci l'originale*, sopra il file stesso.

## Cifra e decifra

`Cifra...` chiede due volte una password e scrive `report-encrypted.pdf`, che chiede quella password quando viene
aperto. Usa AES-256 quando è installato il pacchetto Python `cryptography`; senza di esso viene usato il più debole RC4,
e lo si segnala.

`Decifra...` chiede la password dei PDF cifrati selezionati e scrive `report-decrypted.pdf` senza password.

Un PDF che richiede una password non può essere unito, diviso, usato per estrarre pagine o ruotato: decifrarlo prima.
