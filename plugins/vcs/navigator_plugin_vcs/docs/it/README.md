# Controllo di versione

Il plugin di controllo di versione segna i file nei pannelli per le copie di lavoro di Mercurial, Subversion e Jujutsu,
come il plugin git li segna per git. In una directory di una copia di lavoro, ogni voce cambiata riceve una lettera dopo
il suo nome, nei colori delle voci *VCS* di `Opzioni > Colori`:

| Lettera | Significato |
|---|---|
| `M` | Modificato |
| `A` | Aggiunto |
| `D` | Eliminato, o mancante dal disco |
| `R` | Rinominato, o sostituito |
| `U` | In conflitto |
| `?` | Non tracciato (Mercurial e Subversion; Jujutsu traccia ogni file) |
| `!` | Ignorato, quando lo si chiede nelle impostazioni |

Una directory prende la lettera più forte fra ciò che è cambiato al suo interno, così si può seguire un cambiamento
dall'alto verso il basso.

Le lettere si leggono eseguendo `hg status`, `svn status` o `jj diff --summary` in background quando il pannello legge
la sua directory: il pannello non le aspetta, e appaiono un momento dopo. Vengono rilette ogni volta che il pannello
viene riletto (`Ctrl+R`, dopo una copia, quando un file viene salvato). Nella copia di lavoro non si scrive nulla, e non
si chiede nulla a nessun server: lo stato di Subversion è solo quello della copia di lavoro. Jujutsu registra prima le
modifiche della copia di lavoro, come fa ogni comando `jj`.

Il comando di ciascun tipo deve essere installato (`hg`, `svn`, `jj`); senza di esso, le copie di lavoro di quel tipo
semplicemente non mostrano lettere.

## Jujutsu e git insieme

Un repository Jujutsu creato con `jj git init --colocate` è anche un repository git, e lì compaiono le lettere del
plugin git. Il plugin lascia un repository simile a git, a meno che *colocated_jj* non sia impostato: allora viene
mostrata anche la lettera di Jujutsu, a sinistra di quella di git.

## Impostazioni

In `navigator.ini`, sotto `[plugin_vcs]`:

| Impostazione | Che cosa fa |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Ciascun tipo attivato o disattivato (tutti attivati all'inizio) |
| `colocated_jj` | Le lettere di Jujutsu in un repository che è anche di git (disattivato all'inizio) |
| `show_ignored` | Segna i file ignorati con `!` (disattivato all'inizio: è più lento nelle copie di lavoro grandi) |
