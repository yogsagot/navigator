# Kontrol ng bersyon

Minamarkahan ng plugin ng kontrol ng bersyon ang mga file sa mga panel para sa mga working copy ng Mercurial, Subversion at
Jujutsu, gaya ng pagmamarka ng git plugin sa mga ito para sa git. Sa isang direktoryo ng working copy, bawat entry na
nagbago ay nagkakaroon ng letra pagkatapos ng pangalan nito, sa mga kulay ng mga entry na *VCS* ng `Mga opsyon > Mga kulay`:

| Letra | Kahulugan |
|---|---|
| `M` | Binago |
| `A` | Idinagdag |
| `D` | Binura, o nawawala sa disk |
| `R` | Pinalitan ng pangalan, o pinalitan ng iba |
| `U` | May conflict |
| `?` | Hindi sinusubaybayan (Mercurial at Subversion; sinusubaybayan ng Jujutsu ang bawat file) |
| `!` | Binabalewala, kapag hiniling iyon sa mga setting |

Kinukuha ng direktoryo ang pinakamalakas na letra ng nagbago sa ilalim nito, kaya masusundan mo ang isang pagbabago
mula sa itaas pababa.

Binabasa ang mga letra sa pagpapatakbo ng `hg status`, `svn status` o `jj diff --summary` sa background kapag binabasa
ng panel ang direktoryo nito: hindi naghihintay ang panel sa mga ito, at lumilitaw ang mga ito makalipas ang ilang
sandali. Binabasa muli ang mga ito tuwing binabasa muli ang panel (`Ctrl+R`, pagkatapos ng pagkopya, kapag na-save ang
isang file). Walang isinusulat sa working copy, at walang hinihingi sa anumang server: ang status ng Subversion ay sa
working copy lamang. Itinatala muna ng Jujutsu ang mga pagbabago sa working copy, gaya ng ginagawa ng bawat command na
`jj`.

Dapat naka-install ang command ng bawat uri (`hg`, `svn`, `jj`); kung wala ito, wala lang letrang ipinapakita ang mga
working copy ng uring iyon.

## Jujutsu at git nang magkasama

Ang repository ng Jujutsu na ginawa gamit ang `jj git init --colocate` ay repository rin ng git, at doon ipinapakita
ang mga letra ng git plugin. Iniiwan ng plugin ang ganitong repository sa git maliban kung naka-set ang *colocated_jj*,
at saka ipinapakita rin ang letra ng Jujutsu, sa kaliwa ng sa git.

## Mga Setting

Sa `navigator.ini`, sa ilalim ng `[plugin_vcs]`:

| Setting | Ano ang ginagawa |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Naka-on o naka-off ang bawat uri (naka-on lahat sa simula) |
| `colocated_jj` | Ang mga letra ng Jujutsu sa isang repository na sa git rin (naka-off sa simula) |
| `show_ignored` | Minamarkahan ng `!` ang mga binabalewalang file (naka-off sa simula: mas mabagal ito sa malalaking working copy) |
