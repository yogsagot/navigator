# Konteyner û Android

Pêveka konteyner û Android pelên di hundirê konteynereke Docker an Podman a dixebite de, an li ser telefon an
tabletek Android, di panelekê de vedike: tu dikarî li wan bigerî, wan bibînî û biguherînî, û bi `F5` pelan bikişînî
hundir û derxî. Ew li wir şêlekê jî vedike. Her gav fermanekê dimeşîne: `docker exec`, `podman exec` an `adb shell`,
ji ber vê yekê divê ferman sazkirî be. Tomareke ku fermana wê tune be gewr e, û şîreta wê dibêje çi divê were sazkirin.

## Vekirina konteynerekê an amûrekê

`Amûr > Girêdan > Konteynera Docker...`, *Konteynera Podman...* an *Amûra Android (adb)...* (her wiha di beşa
*Girêdan* a qutiya `Alt+F1`/`Alt+F2` de) rêvebirê girêdanan wekî yê protokolên din vedike. Di bin girêdanên te yên
tomarkirî de ew tiştê ku niha li wir e lîste dike: konteynerên dixebitin bi wêneyên wan re, an amûrên girêdayî bi
modelên wan re. Yekê hilbijêre û *Girêde* bitikîne. `Ctrl+R` lîsteyê dîsa dixwîne, û *Nû* ya hilbijartî wekî
girêdaneke tomarkirî dihêle.

| Rêz | Ew çi ye |
|---|---|
| *Konteyner* | Nav an ID ya konteynerê |
| *Bikarhêner* | Di hundirê konteynerê de wekî kîjan bikarhêner were meşandin (`exec -u`). Vala bikarhênerê konteynerê bi xwe ye |
| *Hejmara rêzê* | Hejmara rêzê ya amûrê, wekî ku `adb devices` lîste dike. Amûreke li ser torê porta xwe jî heye |
| *Peldank* | Cihê ku panel lê dest pê dike. Vala peldanka xebatê ya konteynerê ye, an li ser amûrê `/sdcard` |

Ji rêza fermanê: `nav docker://web/srv`, `nav podman://box/`, an `nav adb://R58M123ABC/sdcard/DCIM`.

Divê li ser amûrê sererastkirina USB vekirî be û ji bo vê komputerê destûr hatibe dayîn. Amûreke ku hêj destûr nedaye
wekî *unauthorized* tê lîstekirin; li ser amûrê destûrê bide, paşê dîsa biceribîne.

## Çi dixebite

Dîtin, guhertin, kopîkirin bo hundir û derve, çêkirina peldankan, navguhertin, jêbirin, taybetmendî û girêdan hemû
dixebitin, wekî li ser pêşkêşkarekê. Ji bo ku pelên konteynerekê werin xwendin, divê şêlek (`sh`) û amûrên asayî
(`ls`, `stat`, `cat`) tê de hebin; konteynereke ku bê wan hatiye avakirin nayê vekirin, û Navigator vê dibêje.
Konteynereke ku dema tê nîşandan radiweste girêdanê digire, û panel vedigere ser dîskê.

## Şêlek li wir

`Amûr > Şêla dûr > Konteynera Docker...`, *Konteynera Podman...* an *Amûra Android (adb)...* di heman rêvebirê
girêdanan de cihekî hildibijêre û li wir di paceyekê de şêlekê vedike: `docker exec -it` bi şêla têketinê ya
bikarhêner, an `adb shell`, di peldanka hilbijartî de. Pace dema şêl diqede tê girtin, û dema ku ferman bi xwe
têk biçe dimîne, da ku tu bikarî bixwînî çima.
