# Mga backup

Binubuksan ng backups plugin ang mga repository ng [restic](https://restic.net) at
[BorgBackup](https://www.borgbackup.org) sa isang panel. Nakalista bilang mga direktoryo ang mga snapshot ng isang
repository, at nasa loob ng bawat isa ang na-save nito. Ipinapakita ng `F3` ang isang file gaya ng dati nitong anyo
noon, at kinokopya ng `F5` ang mga file at direktoryo palabas sa kabilang panel: maaari mong i-restore lang ang
kailangan mo nang hindi nire-restore ang buong snapshot. Walang anuman sa repository ang mababago mula rito.

Ang plugin mismo ang nagpapatakbo ng `restic` o `borg`, kaya dapat naka-install ang ginagamit mo. Kapag wala ang isang
command, naka-grey ang entry nito sa menu, na nagsasabi kung ano ang dapat i-install.

## Pagbubukas ng repository

- `Mga Utility > Link > restic repository...` o `borg repository...`, o ang parehong mga entry sa ilalim ng *Link* sa
  kahon ng `Alt+F1`/`Alt+F2`. I-type ang repository gaya ng pagbibigay mo nito sa tool: isang direktoryo tulad ng
  `/srv/backup`, o isang remote tulad ng `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` o
  `ssh://ann@nas/./borg`.
- Sa direktoryo ng isang repository sa panel, ang *Mga plugin > Buksan bilang backup repository* ng right-click menu.

Isinasara ito ng `Alt+H` (Diskonekta), gaya ng anumang link.

## Ano ang ipinapakita

| Saan | Ano |
|---|---|
| Ang root | restic: bawat snapshot, pinangalanan ayon sa kung kailan ito kinuha at sa maikli nitong id (`2026-12-08_101500_ab12cd34`). borg: bawat archive sa sarili nitong pangalan |
| Sa loob ng snapshot | Ang mga file at direktoryong na-save nito, kasama ang kanilang laki, oras at permiso; ipinapakita ng mga link kung saan sila nakaturo |

Isang direktoryo sa bawat pagkakataon ang inililista ng restic, kaya mabilis bumukas kahit ang napakalaking snapshot.
Buo lang mailista ng borg ang isang archive, kaya binabasa ng unang pagpasok sa isang borg archive ang lahat ng pangalan
ng file nito (isang beses: itinatago ang listahan). Maaaring tumagal nang kaunti ang malaking archive.

Kinukuha muna ng `F3` ang buong file, dahil walang isa man sa dalawang tool ang nakababasa ng bahagi lang ng file.

## Mga password

Kapag naka-encrypt ang repository, hinihingi ng Navigator ang password nito (passphrase ang tawag dito ng borg), at
itinatago ito ng *I-save sa keyring* sa keyring ng desktop. Umaabot ito sa tool sa pamamagitan ng environment nito
(`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), hindi kailanman sa command line na makikita ng ibang program.

Kung ibinibigay na ng iyong environment ang password sa tool (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` at iba pa), walang hinihingi.

Binabasa ng plugin ang mga restic repository nang hindi nila-lock ang mga ito (`--no-lock`), kaya nakapagba-browse ito
habang tumatakbo ang isang backup. Para sa borg, ang command line ng 1.x ang ginagamit.
