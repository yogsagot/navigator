# Mga package

Sinasabi sa iyo ng packages plugin kung saang naka-install na package nanggaling ang isang file, at hinahayaan kang i-browse kung ano ang in-install ng bawat package. Binabasa nito ang sariling package database ng system: ang sa dpkg sa Debian at Ubuntu, ang sa pacman sa Arch, ang sa rpm sa Fedora at openSUSE.

## Ang column na Package

May column na *Package* ang box na *Ayos ng mga Column* (`Alt+K`) para sa detalyadong view, naka-off sa simula: ang package na nag-install ng bawat file. Walang ipinapakita ang mga file na hindi in-install ng anumang package, at ang mga direktoryong pinaghahatian ng ilang package. May *ayon sa package* ang `Alt+B` (ayos ng pagkakasunod).

Sa unang pagkakataong ipakita ang column, binabasa ang package database sa background, na tumatagal nang ilang segundo sa system na maraming package; napupunan ang column kapag tapos na ito. Binabasa itong muli lamang pagkatapos mag-install o mag-alis ng mga package.

## Package ng file na ito

Sinasabi ng *Package ng file na ito* sa right-click menu ng isang file (sa ilalim ng *Mga Plugin*) kung aling package ang nag-install nito, kasama ang bersyon nito, at nag-aalok na ilista ang lahat ng file ng package na iyon bilang listahan ng paghahanap, para tingnan o kopyahin ang mga ito; bumabalik sa direktoryo ang `..`.

Sa system kung saan link ang `/bin` sa `/usr/bin`, nahahanap ang isang file alinman sa dalawang path ang inilista ng package nito.

## Mga naka-install na package

Binubuksan ng `Mga Utility > Link > Mga naka-install na package...`, o ng address na `pkg:///`, ang isang panel ng bawat naka-install na package, kasama ang laki nito kapag naka-install. Nasa loob ng isang package ang mga file na in-install nito, sa kanilang mga direktoryo, gaya ng kalagayan nila ngayon sa disk: tinitingnan ng `F3` ang isa at kinokopya ito palabas ng `F5`. Walang mababago roon.

Sa panel na iyon, dinadala ng *Pumunta sa file sa disk* sa right-click menu (sa ilalim ng *Mga Plugin*) ang panel sa file kung nasaan talaga ito.
