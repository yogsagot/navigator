# Posta

Shtojca mail i hap skedarët e postës ashtu siç Navigator hap një zip: `Enter` mbi një `.eml` (një mesazh) ose një
`.mbox` (një kuti postare me shumë mesazhe) hyn brenda tij. Shihni çfarë ka aty me `F3` dhe kopjoni bashkëngjitjet te
paneli tjetër me `F5`. Asgjë brenda nuk mund të ndryshohet.

## Çfarë ka brenda

Një `.mbox` mban nga një dosje për çdo mesazh, të numëruar sipas radhës që kanë në skedar, me datën dhe subjektin:
`12 2026-12-01 Fatura për nëntorin`. Një `.eml` i mban të njëjtat skedarë drejtpërdrejt.

| Skedari | Çfarë është |
|---|---|
| `message.txt` | Nga kush dhe për kë është, data dhe subjekti, pastaj teksti i mesazhit |
| `message.html` | Versioni HTML i mesazhit, kur e ka (`F3` e shfaq të formatuar) |
| `message.eml` | Mesazhi siç është në skedar, me të gjitha kokat |
| Çdo bashkëngjitje | Me emrin e vet. Dy bashkëngjitje me të njëjtin emër numërohen (`data (2).csv`); një pa emër quhet `attachment-N` |
| Një mesazh i përcjellë | Si `Subject.eml`, ku `Enter` hyn nga ana e vet |

## Skedarë të tjerë poste

Një skedar poste pa njërën nga këto prapashtesa (`Inbox` i Thunderbird-it, një skedar i vetëm i një Maildir-i) hapet
me `Ctrl+PgDn` (`Skedari > Arkivi > Hap arkivin`) mbi të.

Një kuti postare e madhe lexohet një herë kur hapet, nën një kuti që `Esc` e ndalon.

## Cilësimet

`[plugin_mail] enter_opens_mail` në `navigator.ini` (i ndezur në fillim): kur është i fikur, `Enter` mbi një `.eml` ose
`.mbox` e hap si çdo skedar tjetër, në programin tuaj të postës; `Ctrl+PgDn` përsëri hyn brenda. Ndryshimi vlen nga
nisja e ardhshme.
