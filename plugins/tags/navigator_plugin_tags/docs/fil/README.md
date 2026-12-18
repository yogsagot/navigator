# Mga tag

Hinahayaan ka ng tags plugin na lagyan ng tag ang mga file at direktoryo gamit ang sarili mong mga salita ("trabaho", "mga invoice", "babasahin") at hanapin muli ang mga ito ayon sa tag. Ang mga tag ay ang mga ginagamit ng Dolphin ng KDE: iniimbak ang mga ito kasama ng bawat file sa `user.xdg.tags` na extended attribute nito, kaya lumalabas sa Dolphin ang tag na ibinigay sa Navigator at gayundin ang kabaligtaran, at sumasama ang mga ito sa file kapag kinopya o inilipat ito sa parehong uri ng disk.

## Pagtingin sa mga tag

- May `•` pagkatapos ng pangalang may tag sa mga panel.
- May column na *Mga tag* ang box na *Ayos ng mga Column* (`Alt+K`) para sa detalyadong view, nakapatay sa simula, na naglilista ng mga tag ng bawat file.
- May *ayon sa tag* ang `Alt+B` (ayos ng pagkakasunod): una ang mga file na may tag, nakapangkat ayon sa kanilang mga tag, at huli ang mga walang tag.

## Pag-tag ng mga file

Markahan ang mga file (o ilagay ang cursor sa isa) at piliin ang `Mga Utility > Mga plugin > Mga tag (label) > Tag...`, o ang *Mga tag...* sa right-click menu ng panel (sa ilalim ng *Mga Plugin*). Ipinapakita ng box ang mga tag na pinagsasaluhan ng lahat ng file, na pinaghihiwalay ng mga kuwit. Baguhin ang mga ito at pindutin ang `Enter`:

- ang tag na idinagdag mo ay idinaragdag sa bawat markadong file;
- ang tag na inalis mo ay inaalis sa bawat markadong file;
- hindi ginagalaw ang iba pang tag ng bawat file.

Kapag binura ang laman ng linya, inaalis ang mga pinagsasaluhang tag. Hindi maaaring maglaman ng kuwit ang isang tag.

Isinusulat ang mga tag tulad ng pagsulat sa mga attribute ng file (`Alt+E`), kaya maaari itong tanggihan ng plugin na nagbabantay sa iyong mga file, at iniaalok ang *Bilang root* kung saan kulang ang iyong pahintulot. Ibinabalik ng `File > I-undo` (`Ctrl+Z`) ang mga tag sa dati.

## Paghahanap ayon sa tag

Humihingi ng tag ang `Mga Utility > Mga plugin > Mga tag (label) > Hanapin ayon sa tag...` at inililista ang bawat file at direktoryo sa ilalim ng direktoryo ng panel na mayroon nito, anuman ang laki ng titik (nahahanap ng `Red` ang `red`). Ang listahan ay isang listahan ng paghahanap: gamitin ang mga file tulad ng sa anumang panel, at ibinabalik ka ng `..`.

## Kung saan gumagana ang mga tag

Sa mga file lamang sa disk ng computer na ito, at kung saan lamang nag-iimbak ng mga extended attribute ang file system. Ginagawa ito ng mga karaniwang file system ng Linux (ext4, Btrfs, XFS, at tmpfs sa mga bagong kernel); hindi ito ginagawa ng mga drive na FAT at exFAT, at ng ilang network share. Ang file doon ay wala lang talagang tag. Wala ring tag ang mga archive at ang mga remote na panel.
