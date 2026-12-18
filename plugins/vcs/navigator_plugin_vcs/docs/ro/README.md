# Control versiuni

Pluginul de control al versiunilor marchează fișierele din panouri pentru copiile de lucru Mercurial, Subversion și
Jujutsu, așa cum pluginul git le marchează pentru git. Într-un director al unei copii de lucru, fiecare intrare
modificată primește o literă după nume, în culorile intrărilor *VCS* din `Opțiuni > Culori`:

| Literă | Semnificație |
|---|---|
| `M` | Modificat |
| `A` | Adăugat |
| `D` | Șters, sau lipsă de pe disc |
| `R` | Redenumit, sau înlocuit |
| `U` | În conflict |
| `?` | Neurmărit (Mercurial și Subversion; Jujutsu urmărește fiecare fișier) |
| `!` | Ignorat, când acest lucru este cerut în setări |

Un director primește cea mai puternică literă dintre cele ale lucrurilor modificate sub el, așa că puteți urmări o
modificare de sus în jos.

Literele sunt citite rulând `hg status`, `svn status` sau `jj diff --summary` în fundal când panoul își citește
directorul: panoul nu le așteaptă, iar ele apar o clipă mai târziu. Sunt citite din nou de fiecare dată când este citit
și panoul (`Ctrl+R`, după o copiere, când un fișier este salvat). Nimic nu este scris în copia de lucru și nimic nu
este cerut unui server: starea din Subversion este doar a copiei de lucru. Jujutsu înregistrează mai întâi modificările
din copia de lucru, cum face orice comandă `jj`.

Comanda pentru fiecare tip trebuie să fie instalată (`hg`, `svn`, `jj`); fără ea, copiile de lucru de acel tip pur și
simplu nu arată litere.

## Jujutsu și git împreună

Un depozit Jujutsu creat cu `jj git init --colocate` este și un depozit git, iar literele pluginului git apar acolo.
Pluginul lasă un astfel de depozit în seama lui git, cu excepția cazului în care *colocated_jj* este setat; atunci se
arată și litera lui Jujutsu, la stânga celei a lui git.

## Setări

În `navigator.ini`, sub `[plugin_vcs]`:

| Setare | Ce face |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Fiecare tip pornit sau oprit (toate pornite la început) |
| `colocated_jj` | Literele lui Jujutsu într-un depozit care este și al lui git (dezactivată la început) |
| `show_ignored` | Marchează fișierele ignorate cu `!` (dezactivată la început: este mai lent în copii de lucru mari) |
