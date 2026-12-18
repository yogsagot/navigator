# Tag

Il plugin dei tag ti permette di assegnare a file e directory parole tue ("lavoro", "fatture", "da leggere") e di
ritrovarli poi per tag. I tag sono quelli che usa Dolphin di KDE: sono conservati con ogni file nel suo attributo
esteso `user.xdg.tags`, quindi un tag assegnato in Navigator compare in Dolphin e viceversa, e i tag seguono il file
quando viene copiato o spostato su un disco dello stesso tipo.

## Vedere i tag

- Un nome con tag ha un `•` dopo di sé nei pannelli.
- Il riquadro *Impostazione colonne* (`Alt+K`) ha una colonna *Tag...* per la vista dettagliata, disattivata all'inizio,
  che elenca i tag di ogni file.
- `Alt+B` (ordinamento) ha *per tag*: prima i file con tag, raggruppati per tag, per ultimi quelli senza.

## Assegnare tag

Seleziona i file (o metti il cursore su uno) e scegli `Utilità > Plugin > Tag > Assegna tag...`, oppure *Tag...* nel menu
del tasto destro del pannello (sotto *Plugin*). Il riquadro mostra i tag che i file hanno tutti in comune, separati da
virgole. Modificali e premi `Enter`:

- un tag che aggiungi viene aggiunto a ogni file selezionato;
- un tag che togli viene tolto da ogni file selezionato;
- gli altri tag di ciascun file restano come sono.

Svuotare la riga toglie i tag in comune. Un tag non può contenere una virgola.

I tag vengono scritti come gli attributi dei file (`Alt+E`), quindi un plugin che protegge i tuoi file può rifiutare la
scrittura, e *Come root* viene proposto dove non hai i permessi. `File > Annulla` (`Ctrl+Z`) rimette i tag com'erano.

## Trovare per tag

`Utilità > Plugin > Tag > Trova per tag...` chiede un tag ed elenca ogni file e directory sotto la directory del
pannello che lo ha, senza distinguere maiuscole e minuscole (`Red` trova `red`). L'elenco è un elenco di risultati di
ricerca: lavora con i file come in qualsiasi pannello, e `..` ti riporta indietro.

## Dove funzionano i tag

Solo sui file sul disco di questo computer, e solo dove il file system conserva gli attributi estesi. I file system
abituali di Linux lo fanno (ext4, Btrfs, XFS, e tmpfs sui kernel recenti); le unità FAT ed exFAT no, e nemmeno alcune
condivisioni di rete. Lì un file semplicemente non ha tag. Neanche gli archivi e i pannelli remoti ne hanno.
