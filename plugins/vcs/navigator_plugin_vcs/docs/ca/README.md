# Control de versions

El connector de control de versions marca els fitxers als plafons per a les còpies de treball de Mercurial, Subversion i
Jujutsu, de la mateixa manera que el connector git els marca per a git. En un directori d'una còpia de treball, cada
entrada canviada rep una lletra després del seu nom, amb els colors de les entrades *VCS* d'`Opcions > Colors`:

| Lletra | Significat |
|---|---|
| `M` | Modificat |
| `A` | Afegit |
| `D` | Suprimit, o absent del disc |
| `R` | Reanomenat, o substituït |
| `U` | En conflicte |
| `?` | Sense seguiment (Mercurial i Subversion; Jujutsu fa el seguiment de tots els fitxers) |
| `!` | Ignorat, quan es demana a la configuració |

Un directori pren la lletra més forta del que ha canviat a sota seu, de manera que podeu seguir un canvi des de dalt
cap avall.

Les lletres es llegeixen executant `hg status`, `svn status` o `jj diff --summary` en segon pla quan el plafó llegeix el
seu directori: el plafó no les espera, i apareixen un moment després. Es tornen a llegir cada vegada que es torna a
llegir el plafó (`Ctrl+R`, després d'una còpia, quan es desa un fitxer). No s'escriu res a la còpia de treball i no es
pregunta res a cap servidor: l'estat de Subversion és només el de la còpia de treball. Jujutsu primer enregistra els
canvis de la còpia de treball, com fa qualsevol ordre `jj`.

L'ordre de cada tipus ha d'estar instal·lada (`hg`, `svn`, `jj`); sense ella, les còpies de treball d'aquest tipus
simplement no mostren cap lletra.

## Jujutsu i git junts

Un dipòsit de Jujutsu creat amb `jj git init --colocate` també és un dipòsit de git, i s'hi mostren les lletres del
connector git. El connector deixa aquest dipòsit a git tret que *colocated_jj* estigui activat; aleshores també es
mostra la lletra de Jujutsu, a l'esquerra de la de git.

## Configuració

A `navigator.ini`, sota `[plugin_vcs]`:

| Paràmetre | Què fa |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Cada tipus activat o desactivat (tots activats al principi) |
| `colocated_jj` | Les lletres de Jujutsu en un dipòsit que també és de git (desactivat al principi) |
| `show_ignored` | Marca els fitxers ignorats amb `!` (desactivat al principi: és més lent en còpies de treball grans) |
