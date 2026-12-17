# Atsarginės kopijos

Atsarginių kopijų papildinys atveria [restic](https://restic.net) ir [BorgBackup](https://www.borgbackup.org)
saugyklas skydelyje. Saugyklos momentinės kopijos rodomos kaip katalogai, o kiekviename jų yra tai, ką ji išsaugojo.
`F3` parodo failą tokį, koks jis buvo tada, o `F5` kopijuoja failus ir katalogus į kitą skydelį: galite atkurti tik
tai, ko reikia, neatkurdami visos momentinės kopijos. Saugykloje čia nieko pakeisti negalima.

Papildinys pats paleidžia `restic` arba `borg`, todėl tas, kurį naudojate, turi būti įdiegtas. Jei komandos nėra, jos
meniu punktas yra pilkas ir nurodo, ką įdiegti.

## Saugyklos atvėrimas

- `Įrankiai > Ryšys > restic saugykla...` arba `borg saugykla...`, arba tie patys punktai dalyje *Ryšys* dėžėje
  `Alt+F1`/`Alt+F2`. Įveskite saugyklą taip, kaip ją nurodytumėte įrankiui: katalogą, pavyzdžiui, `/srv/backup`,
  arba nuotolinę, pavyzdžiui, `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` ar `ssh://ann@nas/./borg`.
- Ant saugyklos katalogo skydelyje dešiniojo spustelėjimo meniu *Papildiniai > Atverti kaip atsarginių kopijų saugyklą*.

`Alt+H` (Atsijungti) ją uždaro, kaip ir bet kurį ryšį.

## Kas rodoma

| Kur | Kas |
|---|---|
| Šaknyje | restic: kiekviena momentinė kopija, pavadinta pagal jos sukūrimo laiką ir trumpąjį id (`2026-12-08_101500_ab12cd34`). borg: kiekvienas archyvas savo pavadinimu |
| Momentinės kopijos viduje | Jos išsaugoti failai ir katalogai su dydžiais, laikais ir leidimais; nuorodos rodo, kur jos rodė |

restic pateikia po vieną katalogą, todėl net didžiulė momentinė kopija atsiveria greitai. borg archyvą gali pateikti
tik visą iš karto, todėl pirmas žingsnis į borg archyvą nuskaito visus jo failų vardus (vieną kartą: sąrašas
išlaikomas). Didelis archyvas gali užtrukti.

`F3` pirma parsiunčia visą failą, nes nė vienas įrankis negali perskaityti failo dalies.

## Slaptažodžiai

Kai saugykla šifruota, Navigator paklausia jos slaptažodžio (borg jį vadina slaptafraze), o *Įrašyti į raktinę* jį
išlaiko darbalaukio raktinėje. Įrankį jis pasiekia per aplinką (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), niekada ne per
komandinę eilutę, kurią galėtų matyti kitos programos.

Jei jūsų aplinka jau suteikia įrankiui slaptažodį (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` ir panašiai), nieko neklausiama.

Papildinys skaito restic saugyklas jų neužrakindamas (`--no-lock`), todėl gali naršyti, kol vyksta atsarginis
kopijavimas. Su borg naudojama 1.x komandinė eilutė.
