# Paketai

Paketų papildinys parodo, iš kurio įdiegto paketo atsirado failas, ir leidžia naršyti, ką įdiegė kiekvienas paketas. Jis skaito pačios sistemos paketų duomenų bazę: Debian ir Ubuntu sistemose – dpkg, Arch – pacman, Fedora ir openSUSE – rpm.

## Paketo stulpelis

Langas *Stulpelių sąranka* (`Alt+K`) detaliam rodiniui siūlo stulpelį *Paketas*, iš pradžių išjungtą: paketą, kuris įdiegė kiekvieną failą. Failams, kurių neįdiegė joks paketas, ir katalogams, kuriais dalijasi keli paketai, nieko nerodoma. `Alt+B` (rikiavimo tvarka) siūlo *pagal paketą*.

Kai stulpelis parodomas pirmą kartą, paketų duomenų bazė skaitoma fone; sistemoje su daug paketų tai užtrunka kelias sekundes, o baigus stulpelis užpildomas. Iš naujo ji skaitoma tik įdiegus ar pašalinus paketus.

## Šio failo paketas

*Šio failo paketas* failo kontekstiniame meniu (skyriuje *Papildiniai*) nurodo, kuris paketas jį įdiegė, kartu su jo versija, ir siūlo išvardyti visus to paketo failus kaip paieškos sąrašą, kad galėtumėte juos peržiūrėti ar nukopijuoti; `..` grąžina į katalogą.

Sistemoje, kur `/bin` yra nuoroda į `/usr/bin`, failas randamas, kurį iš šių dviejų kelių bebūtų nurodęs jo paketas.

## Įdiegti paketai

`Įrankiai > Ryšys > Įdiegti paketai...` arba adresas `pkg:///` atveria skydelį su visais įdiegtais paketais ir jų įdiegtu dydžiu. Paketo viduje yra jo įdiegti failai, savo kataloguose, tokie, kokie dabar yra diske: `F3` vieną peržiūri, o `F5` jį nukopijuoja. Ten nieko negalima pakeisti.

Tame skydelyje *Eiti į failą diske* kontekstiniame meniu (skyriuje *Papildiniai*) nuveda skydelį ten, kur failas iš tikrųjų yra.
