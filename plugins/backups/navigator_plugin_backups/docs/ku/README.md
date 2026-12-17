# Paşvekişandin

Pêveka paşvekişandinê ambarên [restic](https://restic.net) û [BorgBackup](https://www.borgbackup.org) di panelekê de
vedike. Wêneyên rewşê yên ambarekê wekî peldankan tên lîstekirin, û di her yekê de ew heye ku wê tomar kiriye. `F3`
pelekê wekî ku wê demê bû nîşan dide, û `F5` pel û peldankan derdixe û li panela din kopî dike: tu dikarî tenê tiştê
ku hewce dike vegerînî, bêyî ku tevahiya wêneya rewşê vegerînî. Ji vir tu tiştek di ambarê de nayê guhertin.

Pêvek `restic` an `borg` bi xwe dimeşîne, ji ber vê yekê ya ku tu bi kar tînî divê sazkirî be. Heke fermanek tune be,
tomara wê ya menuyê gewr dibe, û ew dibêje çi divê were sazkirin.

## Vekirina ambarekê

- `Amûr > Girêdan > Ambara restic...` an `Ambara borg...`, an heman tomar di beşa *Girêdan* a qutiya
  `Alt+F1`/`Alt+F2` de. Ambarê wekî ku tu ê bidî amûrê binivîse: peldankek wekî `/srv/backup`, an yekî dûr wekî
  `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` an `ssh://ann@nas/./borg`.
- Li ser peldanka ambarekê di panelekê de, di menuya klîka rastê de *Pêvek > Wek ambara paşvekişandinê veke*.

`Alt+H` (Qet bike) wê digire, wekî ku her girêdanê digire.

## Çi tê nîşandan

| Li ku | Çi |
|---|---|
| Kok | restic: her wêneya rewşê, bi dema ku hatiye girtin û id-ya xwe ya kurt bi nav kirî (`2026-12-08_101500_ab12cd34`). borg: her arşîv bi navê xwe |
| Di nav wêneyeke rewşê de | Pel û peldankên ku wê tomar kirine, bi mezinahî, dem û destûrên wan; girêdan nîşan didin ku ber bi ku ve diçûn |

restic her carê peldankekê lîste dike, ji ber vê yekê wêneyeke rewşê ya pir mezin jî zû vedibe. borg tenê dikare
arşîvekê bi tevahî lîste bike, ji ber vê yekê gava yekem a nav arşîveke borg hemû navên pelên wê dixwîne (carekê:
lîste tê hiştin). Arşîveke mezin dikare demekê bigire.

`F3` pêşî tevahiya pelê tîne, ji ber ku ti amûr nikare beşekê ji pelê bixwîne.

## Şîfre

Dema ku ambar şîfrekirî be, Navigator şîfreya wê dipirse (borg jê re rista şîfreyê dibêje), û *Di kilîtdankê de tomar
bike* wê di kilîtdanka sermaseyê de dihêle. Ew bi rêya hawîrdorê digihîje amûrê (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), qet ne li ser rêzika fermanê ya ku bernameyên din dikarin bibînin.

Heke hawîrdora te jixwe şîfreyê dide amûrê (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` û
yên wekî wan), tu tişt nayê pirsîn.

Pêvek ambarên restic bêyî kilîtkirina wan dixwîne (`--no-lock`), ji ber vê yekê ew dikare bigere dema ku
paşvekişandinek dimeşe. Ji bo borg, rêzika fermanê ya 1.x tê bikaranîn.
