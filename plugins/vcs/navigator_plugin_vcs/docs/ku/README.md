# Kontrola guhertoyan

Pêveka kontrola guhertoyan di panelan de pelên kopiyên xebatê yên Mercurial, Subversion û Jujutsu nîşan dike, bi heman
awayî ku pêveka git wan ji bo git nîşan dike. Di peldankeke kopiya xebatê de her tomara guherî piştî navê xwe tîpekê
distîne, bi rengên tomarên *VCS* ên `Vebijark > Reng`:

| Tîp | Wate |
|---|---|
| `M` | Guherî |
| `A` | Lêzêdekirî |
| `D` | Jêbirî, an ji dîskê winda |
| `R` | Navguherî, an bi yekî din hatiye guhertin |
| `U` | Di nakokiyê de |
| `?` | Neşopandî (Mercurial û Subversion; Jujutsu her pelî dişopîne) |
| `!` | Paşguhkirî, dema ku ev di mîhengan de hatibe xwestin |

Peldank tîpa herî xurt a tiştên ku di binê wê de hatine guhertin digire, ji ber vê yekê hûn dikarin guhertinekê ji jor
ve ber bi jêr ve bişopînin.

Tîp bi xebitandina `hg status`, `svn status` an `jj diff --summary` li paşxanê tên xwendin, dema ku panel peldanka xwe
dixwîne: panel li benda wan namîne, û ew piştî kêliyekê xuya dibin. Her car ku panel ji nû ve tê xwendin (`Ctrl+R`,
piştî kopîkirinê, dema ku pelek tê tomarkirin), ew jî ji nû ve tên xwendin. Tiştek li kopiya xebatê nayê nivîsandin, û
tiştek ji serverê nayê pirsîn: rewşa Subversion tenê ya kopiya xebatê ye. Jujutsu pêşî guhertinên kopiya xebatê tomar
dike, wekî ku her fermana `jj` dike.

Fermana her cureyî divê sazkirî be (`hg`, `svn`, `jj`); bêyî wê, kopiyên xebatê yên wê cureyê bi tenê tu tîpan nîşan
nadin.

## Jujutsu û git bi hev re

Depoyeke Jujutsu ya ku bi `jj git init --colocate` hatiye çêkirin depoyeke git jî ye, û tîpên pêveka git li wir xuya
dibin. Pêvek depoyeke wiha ji git re dihêle, heta ku *colocated_jj* neyê danîn; dema ku hatibe danîn, tîpa Jujutsu jî
tê nîşandan, li milê çepê yê tîpa git.

## Mîheng

Di `navigator.ini` de, di beşa `[plugin_vcs]` de:

| Mîheng | Çi dike |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Her cure vekirî an girtî (di destpêkê de hemû vekirî) |
| `colocated_jj` | Tîpên Jujutsu di depoyeke ku ya git jî ye de (di destpêkê de girtî) |
| `show_ignored` | Pelên paşguhkirî bi `!` nîşan bike (di destpêkê de girtî: di kopiyên xebatê yên mezin de hêdîtir e) |
