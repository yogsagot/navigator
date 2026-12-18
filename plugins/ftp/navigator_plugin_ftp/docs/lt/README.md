# FTP

FTP papildinys skydelyje atveria FTP arba FTPS serverio failus: juos galima naršyti, peržiūrėti ir redaguoti, o
failus kopijuoti į ten ir iš ten su `F5`. Nieko diegti nereikia: FTP yra Python dalis.

## Serverio atvėrimas

`Įrankiai > Ryšys > FTP...` (arba *FTP* dalyje *Ryšys* dėžėje `Alt+F1`/`Alt+F2`) atveria ryšių tvarkytuvę, tokią
pat kaip kitų protokolų (Pagalbos puslapis *Ryšiai*), su viena papildoma eilute:

- *Šifruoti TLS (FTPS)*: pažymėjus, seansas ir duomenys eina per TLS (`ftps://`); nepažymėjus, tai paprastas FTP
  (`ftp://`). Naujas ryšys pradedamas nepažymėtas.

Jei *Naudotojas* paliekamas tuščias, prisijungiama anonimiškai (anonymous). Slaptažodžio paklausiama, kai serveris
jo nori, ir jį galima laikyti darbalaukio raktinėje.

Iš komandų eilutės: `nav ftp://user@host/dir` arba `nav ftps://host/`.

## Kas veikia

Sąrašo gavimas, peržiūra, redagavimas, kopijavimas į ten ir iš ten, katalogų kūrimas, pervadinimas, šalinimas ir
teisių keitimas veikia kaip diske. Serveris, kuris savo failus išvardija su `MLSD`, pateikia tikslius jų laikus;
senesnio serverio `LIST` perskaitomas kiek įmanoma geriau. Ryšys, kurį serveris nutraukia, užmezgamas iš naujo.
