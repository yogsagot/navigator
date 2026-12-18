# Žymos

Žymų papildinys leidžia žymėti failus ir katalogus savo žodžiais („darbas“, „sąskaitos“, „perskaityti“) ir vėliau juos vėl rasti pagal žymą. Žymos yra tos pačios, kurias naudoja KDE Dolphin: jos saugomos kartu su kiekvienu failu, jo išplėstiniame atribute `user.xdg.tags`, todėl Navigator suteikta žyma matoma Dolphin ir atvirkščiai, o kopijuojant ar perkeliant failą to paties tipo diske žymos keliauja kartu su juo.

## Žymų peržiūra

- Vardas su žyma skydeliuose turi `•` po savęs.
- Lange *Stulpelių sąranka* (`Alt+K`) yra detaliam rodiniui skirtas stulpelis *Žymos*, iš pradžių išjungtas, kuriame išvardijamos kiekvieno failo žymos.
- `Alt+B` (rikiavimo tvarka) siūlo *pagal žymas*: pirmiausia failai su žymomis, sugrupuoti pagal jų žymas, o failai be žymų paskutiniai.

## Failų žymėjimas

Pažymėkite failus (arba užveskite žymeklį ant vieno) ir pasirinkite `Įrankiai > Papildiniai > Žymos > Žymėti...` arba *Žymos...* skydelio kontekstiniame meniu (skyriuje *Papildiniai*). Lange rodomos žymos, kurias turi visi šie failai, atskirtos kableliais. Pakeiskite jas ir paspauskite `Enter`:

- pridėta žyma pridedama kiekvienam pažymėtam failui;
- pašalinta žyma nuimama nuo kiekvieno pažymėto failo;
- kitos kiekvieno failo žymos paliekamos ramybėje.

Išvalius eilutę, bendros žymos nuimamos. Žymoje negali būti kablelio.

Žymos rašomos taip pat kaip failų atributai (`Alt+E`), todėl jūsų failus saugantis papildinys gali tai atmesti, o ten, kur jums trūksta teisių, siūloma *Kaip root*. `Failas > Anuliuoti` (`Ctrl+Z`) grąžina žymas tokias, kokios buvo.

## Paieška pagal žymą

`Įrankiai > Papildiniai > Žymos > Rasti pagal žymą...` paklausia žymos ir išvardija visus failus ir katalogus po skydelio katalogu, kurie ją turi, nepaisant raidžių dydžio (`Red` randa `red`). Sąrašas yra paieškos sąrašas: dirbkite su failais kaip bet kuriame skydelyje, o `..` grąžina atgal.

## Kur žymos veikia

Tik su šio kompiuterio disko failais ir tik ten, kur failų sistema saugo išplėstinius atributus. Įprastos Linux failų sistemos juos saugo (ext4, Btrfs, XFS ir tmpfs naujesniuose branduoliuose); FAT ir exFAT diskai nesaugo, kai kurie tinklo bendriniai ištekliai irgi ne. Ten esantis failas tiesiog neturi žymų. Archyvai ir nuotoliniai skydeliai jų irgi neturi.
